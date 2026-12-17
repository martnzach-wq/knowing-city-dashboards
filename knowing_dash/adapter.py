"""Generic adapter of the regsim strategy dashboard for the KNOWING integrated SD model, built from a city
configuration (`knowing_dash.schema.CityDashboard`).

What a city cannot express as configuration lives in its hook module (`hook:` in the configuration), a python file
that may define:

    load_model(sd_model_path)                    -> model (default: regsim.causal.sd_knowing.load)
    init(adapter)                                one-off set-up after the model is loaded (e.g. reference rows)
    configure(adapter, multipliers, options)     -> city configuration of one run (default: knowing_dash.levers)
    run(adapter, multipliers, options)           -> results table (default: strategy_outcomes of configure)
    preset_options(adapter, solution)            -> options of a saved solution (default: solution["options"])
    reference(adapter, ref)                      -> results of a reference run (default: base city at ref.pi)
"""

from __future__ import annotations

import base64
import importlib.util
import json
import multiprocessing as mp
import os
from pathlib import Path
from types import ModuleType

import pandas as pd
from regsim.app.strategy_adapter import (
    ContextFigure,
    ExternalSeries,
    Facet,
    LeverSpec,
    Logo,
    Marker,
    OptionSpec,
    SeriesSpec,
    StrategyAdapter,
    TargetSpec,
)

from knowing_dash import levels
from knowing_dash.schema import CityDashboard, SeriesDef, TargetsFromStrategy

_ADAPTER: SDAdapter | None = None


def _pool_run(args):
    m, o = args
    return _ADAPTER.run(m, o)


def _pool_init(config_path: str, sd_model: str):
    """Worker set-up for the "spawn" start method (Windows): each worker builds the adapter once."""
    global _ADAPTER
    if _ADAPTER is None:
        _ADAPTER = SDAdapter(config_path, sd_model, workers=1)


ASSETS = Path(__file__).resolve().parent / "assets"
MIME = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}


def _logo(d, root: Path) -> Logo | None:
    """The logo of the title row as a data URI (served with the page, also behind a proxy sub-path); None if the
    configuration has none or the environment variable DASH_LOGO is "off"."""
    if d is None or os.environ.get("DASH_LOGO", "").lower() in ("off", "0", "false", "no"):
        return None
    path = root / d.file if (root / d.file).is_file() else ASSETS / d.file
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return Logo(f"data:{MIME[path.suffix.lower()]};base64,{data}", dict(d.alt), d.height, d.href)


def _load_hook(path: Path | None) -> ModuleType | None:
    if path is None:
        return None
    spec = importlib.util.spec_from_file_location(f"knowing_dash_hook_{path.stem}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _series(s: SeriesDef) -> SeriesSpec:
    return SeriesSpec(
        s.quantity,
        dict(s.label),
        dict(s.unit),
        scale=s.scale,
        relative_to=s.relative_to,
        help=dict(s.help),
        overlay=s.overlay,
        negative=dict(s.negative),
    )


def _tag(v):
    return tuple(v) if isinstance(v, list) else v


class SDAdapter(StrategyAdapter):
    """StrategyAdapter of one city of the KNOWING SD model, from its dashboard configuration."""

    def __init__(self, config_path: str | Path, sd_model: str, workers: int = 4):
        global _ADAPTER
        self.config_path = Path(config_path).resolve()
        self.root = self.config_path.parent
        self.cfg = CityDashboard.load(self.config_path)
        self.sd_model, self.workers, self._pool = sd_model, workers, None
        c = self.cfg
        self.hooks = _load_hook(self.root / c.hook if c.hook else None)
        self.model = self._hook("load_model", None, sd_model) or _default_model(sd_model)
        self.base = self.model.city(c.city)
        import dataclasses

        # optional submodels of the SD model, switched on by name
        for sub in ("heat_health", "flooding", "microclimate"):
            if getattr(c, sub):
                self.base = dataclasses.replace(self.base, **{sub: getattr(self.model.city_config, getattr(c, sub))})
        self.title = dict(c.title)
        self.description = dict(c.description)
        self.logo = _logo(c.logo, self.root)
        self.languages = tuple(c.languages)
        self.sectors = {k: dict(v) for k, v in c.sectors.items()}
        self.levers = [
            LeverSpec(
                lv.key,
                lv.sector,
                dict(lv.label),
                lo=lv.lo,
                hi=lv.hi,
                step=lv.step,
                effect=lv.effect,
                confidence=lv.confidence,
                level=dict(lv.level),
                gaps=tuple(lv.gaps),
                help=dict(lv.help),
            )
            for lv in c.levers
        ]
        self._lever_defs = {lv.key: lv for lv in c.levers}
        self.options = [
            OptionSpec(o.key, dict(o.label), tuple((v, dict(t)) for v, t in o.choices), o.default) for o in c.options
        ]
        self.driver = None
        if c.climate.driver:
            from knowing_dash import climate

            self.driver = pd.read_csv(self.root / c.climate.driver)
            key = c.climate.option or "climate"
            members = [f"{g}/{x}" for g, x in self.driver[["gcm", "ssp"]].drop_duplicates().itertuples(index=False)]
            self._members = members
            choices = (
                ("reference", dict(c.climate.reference_label)),
                *((m, {lg: climate.member_label(m) for lg in c.languages}) for m in members),
            )
            self.options.insert(0, OptionSpec(key, dict(c.climate.label), choices, "reference"))
        self.response_bands = tuple(c.response_bands)
        self.pathways = [_series(s) for s in c.pathways]
        self.stacks = {k: [_series(s) for s in v] for k, v in c.stacks.items()}
        self.lines = {k: [_series(s) for s in v] for k, v in c.lines.items()}
        self.stacked_lines = tuple(c.stacked_lines)
        self.help = {k: dict(v) for k, v in c.help.items()}
        if c.climate.driver and c.climate.help:
            self.help.setdefault(c.climate.option or "climate", dict(c.climate.help))
        self.facets = [
            Facet(f.key, dict(f.label), tuple((v, dict(t)) for v, t in f.values), tuple(f.open)) for f in c.facets
        ]
        self.tags = {k: {f: _tag(v) for f, v in d.items()} for k, d in c.tags.items()}
        self.targets = self._targets()
        self.markers = [Marker(m.year, dict(m.label), tuple(m.quantities), dict(m.help)) for m in c.markers]
        self.context_figures = {k: self._context_figure(f) for k, f in c.context_figures.items()}
        self.external_series = [self._external_series(e) for e in c.external_series]
        if c.climate.series == "all":
            parts = [p for group in (*self.stacks.values(), *self.lines.values()) for p in group]
            self.climate_series = [*self.pathways, *parts] if (c.climate.option or c.climate.driver) else []
        else:
            self.climate_series = [s for s in self._all_series() if s.quantity in c.climate.series]
        gaps = self.root / c.data_gaps if c.data_gaps else None
        self.data_gaps = pd.read_csv(gaps) if gaps is not None and gaps.exists() else None
        self._hook("init", None, self)
        self.presets = self._presets()
        self.references = {
            name: {"label": dict(r.label), "results": self._hook("reference", None, self, r) or self._reference(r)}
            for name, r in c.references.items()
        }
        # the first reference is drawn live: every lever at its lowest setting under the chosen assumptions (K14)
        self.reference_live = next(iter(self.references), None)
        _ADAPTER = self

    # ---- set-up ---------------------------------------------------------------------------------------------
    def _hook(self, name: str, default, *args):
        fn = getattr(self.hooks, name, None) if self.hooks else None
        return fn(*args) if fn else default

    def _all_series(self) -> list[SeriesSpec]:
        return [*self.pathways, *(p for g in (*self.stacks.values(), *self.lines.values()) for p in g)]

    def _targets(self) -> list[TargetSpec]:
        t = self.cfg.targets
        if isinstance(t, TargetsFromStrategy):
            from regsim.config import StrategyFile

            strategy = StrategyFile.from_yaml(self.root / t.file)
            out = []
            for o in strategy.outcomes:
                if not o.bound:
                    continue
                for y, v in o.values.items():
                    if v is None:
                        continue
                    pct = o.quantity in t.percent
                    out.append(
                        TargetSpec(
                            o.quantity,
                            y,
                            v,
                            dict(t.labels.get(o.quantity, {"en": o.quantity})),
                            relative_to=o.relative_to,
                            bound=o.bound,
                            hard=o.quantity in t.hard,
                            scale=100.0 if pct else 1.0,
                            unit="%" if pct else "",
                        )
                    )
            return out
        return [
            TargetSpec(
                x.quantity,
                x.year,
                x.value,
                dict(x.label),
                relative_to=x.relative_to,
                bound=x.bound,
                hard=x.hard,
                scale=x.scale,
                unit=x.unit,
            )
            for x in t
        ]

    def _external_series(self, spec) -> ExternalSeries:
        from knowing_dash import figures

        table = figures.read_table(spec, self.root, self.sd_model).dropna(subset=[spec.column])
        values = tuple((int(y), float(v)) for y, v in zip(table["year"], table[spec.column], strict=True))
        return ExternalSeries(
            spec.quantity, dict(spec.label), values, dict(spec.help), spec.dash, spec.symbol, spec.hidden
        )

    def _context_figure(self, spec) -> ContextFigure:
        from knowing_dash import figures

        table = figures.read_table(spec, self.root, self.sd_model)
        return ContextFigure(lambda lang, spec=spec, table=table: figures.range_figure(spec, table, lang))

    def _presets(self) -> dict:
        out = {}
        for name, p in self.cfg.presets.items():
            mults, opts = dict(p.multipliers), dict(p.options)
            if p.file:
                f = self.root / p.file
                if not f.exists():
                    continue
                sol = json.loads(f.read_text())
                mults = sol["multipliers"]
                opts = self._hook("preset_options", None, self, sol) or sol.get("options", opts)
            out[name] = {"label": dict(p.label), "help": dict(p.help) or None, "multipliers": mults, "options": opts}
        return out

    def _reference(self, ref) -> pd.DataFrame:
        from regsim.causal.strategy import strategy_outcomes

        return self._per_capita(strategy_outcomes(self.model, self.base, ref.pi))

    def _per_capita(self, res: pd.DataFrame) -> pd.DataFrame:
        pc = self.cfg.per_capita
        if pc is None:
            return res
        import numpy as np

        ys = sorted(pc.population)
        pop = np.interp(res.index.to_numpy(float), ys, [pc.population[y] for y in ys])
        res = res.copy()
        res["population_per_capita"] = pop
        for q in pc.quantities:
            res[f"{q}_per_capita"] = res[q].to_numpy(float) * 1000.0 / pop
        return res

    # ---- runs -----------------------------------------------------------------------------------------------
    def configure(self, multipliers: dict, options: dict):
        cfg = self._hook("configure", None, self, multipliers, options)
        if cfg is None:
            from knowing_dash import levers as built_in

            cfg = built_in.configure(self, multipliers, options)
        return cfg

    def run(self, multipliers, options):
        res = self._hook("run", None, self, multipliers, options)
        if res is not None:
            return res
        from regsim.causal.strategy import strategy_outcomes

        city = self.configure(multipliers, options)
        member = None
        if self.driver is not None:
            from knowing_dash import climate

            member = options.get(self.cfg.climate.option or "climate", "reference")
            city = climate.apply_member(city, self.driver, member, self.cfg.climate)
        res = strategy_outcomes(self.model, city, self.cfg.pi)
        if self.driver is not None and self.cfg.climate.indicators:
            from knowing_dash import climate

            show = member if member != "reference" else self.cfg.climate.indicator_member
            res = climate.join_indicators(res, self.driver, show, self.cfg.climate.indicators)
        return self._per_capita(res)

    @property
    def pool(self):
        """Process pool for parallel runs, created on first use: "fork" where available, else "spawn" (Windows;
        each worker builds the adapter once). DASH_MP_START overrides the start method."""
        if self._pool is None and self.workers > 1:
            method = os.environ.get("DASH_MP_START") or ("fork" if "fork" in mp.get_all_start_methods() else "spawn")
            ctx = mp.get_context(method)
            self._pool = (
                ctx.Pool(self.workers)
                if method == "fork"
                else ctx.Pool(self.workers, initializer=_pool_init, initargs=(str(self.config_path), self.sd_model))
            )
        return self._pool

    def close(self):
        if self._pool is not None:
            self._pool.terminate()
            self._pool = None

    def run_many(self, scenarios):
        if self.pool is None:
            return super().run_many(scenarios)
        return self.pool.map(_pool_run, scenarios)

    def run_climate_band(self, multipliers, options):
        """Runs over every choice of the climate option; long table of the climate series."""
        key = self.cfg.climate.option or ("climate" if self.driver is not None else None)
        if not key or not self.climate_series:
            return None
        members = [v for v, _ in next(o for o in self.options if o.key == key).choices]
        if self.driver is not None:
            members = self._members  # the reference choice is not a member of the band
        opts = {k: v for k, v in options.items() if k != "band"}
        runs = self.run_many([(multipliers, {**opts, key: m}) for m in members])
        qs = list(dict.fromkeys(sp.quantity for sp in self.climate_series))
        rows = []
        for m, res in zip(members, runs, strict=True):
            long = res[[q for q in qs if q in res.columns]].reset_index().melt(id_vars="year", var_name="quantity")
            rows.append(long.assign(member=m))
        return pd.concat(rows, ignore_index=True).dropna(subset=["value"])

    # ---- texts ----------------------------------------------------------------------------------------------
    def level_text(self, key, m, lang):
        return levels.level_text(self._lever_defs[key], m, lang)


def _default_model(sd_model: str):
    from regsim.causal import sd_knowing

    return sd_knowing.load(sd_model)
