"""Configuration schema of a city dashboard (`cities/<city>/dashboard.yaml`).

Every city is described by one file of this schema. City-specific behaviour that is not configuration lives in a hook
module named by `hook` (see `knowing_dash.adapter`). Texts are given per language, e.g. `{en: "...", de: "..."}`.
"""

from __future__ import annotations

from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field

SCHEMA_VERSION = 1
Text = dict[str, str]


class _Model(BaseModel):
    model_config = ConfigDict(extra="forbid")


class LevelFormat(_Model):
    """How a lever at multiple m is written in natural units.

    multiple:   the level at m (`template`), else "share of the strategy level" with the level as text
    linear:     offset + m × slope, with a unit (e.g. installed capacity)
    tempo:      target year = base + (stated - base) / m
    accelerate: below or at 1 as multiple; above 1 "level; path m× faster (state of base + span in year)"

    `template`: the level with its numbers in braces, written in English number format: {25} is 25 at m = 1 and
    m × 25 otherwise (a measure that is absent in the reference); {0.4:80} is 0.4 in the reference and 80 at m = 1,
    linear in m (a path between reference and strategy).
    """

    kind: Literal["multiple", "linear", "tempo", "accelerate"] = "multiple"
    offset: float = 0.0
    slope: float = 1.0
    unit: Text = Field(default_factory=dict)
    base: int = 2024
    stated: int = 2030
    span: int = 15
    template: Text = Field(default_factory=dict)


class LeverDef(_Model):
    key: str  # backcast group or built-in lever name
    sector: str  # key of `sectors`
    label: Text
    lo: float = 0.0
    hi: float = 2.0
    step: float = 0.01
    effect: str = "modelled"  # modelled, stated effect, exogenous path
    confidence: str = "stated"  # stated, derived, assumed
    level: Text = Field(default_factory=dict)  # the level at m = 1, in natural units
    gaps: list[str] = Field(default_factory=list)  # ids of the data-gap register
    help: Text = Field(default_factory=dict)
    level_format: LevelFormat = Field(default_factory=LevelFormat)
    # built-in mechanism (knowing_dash.levers); empty: the city hook applies the lever
    apply: dict = Field(default_factory=dict)


class SeriesDef(_Model):
    quantity: str
    label: Text
    unit: Text = Field(default_factory=dict)
    scale: float = 1.0
    relative_to: int | None = None
    help: Text = Field(default_factory=dict)
    overlay: bool = False  # in a stacked chart: a line over the bars, not stacked
    # in a stacked chart: label of the negative part; the series is split by sign (e.g. net import and net export)
    negative: Text = Field(default_factory=dict)


class OptionDef(_Model):
    key: str
    label: Text
    choices: list[tuple[str, Text]]
    default: str = ""


class FacetDef(_Model):
    key: str
    label: Text
    values: list[tuple[str, Text]]
    open: list[str] = Field(default_factory=list)


class TargetDef(_Model):
    quantity: str
    year: int
    value: float
    label: Text
    relative_to: int | None = None
    bound: Literal["max", "min"] = "max"
    hard: bool = True
    scale: float = 1.0
    unit: str = ""


class TargetsFromStrategy(_Model):
    """Targets read from the `outcomes` of a regsim strategy file (the file the backcast uses), so that the
    dashboard and the backcast never disagree. Outcomes without a bound are context only and not shown."""

    file: str  # relative to the configuration file
    hard: list[str] = Field(default_factory=list)  # quantities that are hard targets
    labels: dict[str, Text] = Field(default_factory=dict)
    percent: list[str] = Field(default_factory=list)  # level targets shown as % (scale 100)


class PresetDef(_Model):
    label: Text
    help: Text = Field(default_factory=dict)
    file: str | None = None  # saved solution (json with "multipliers"), relative to the configuration file
    multipliers: dict[str, float] = Field(default_factory=dict)
    options: dict[str, str] = Field(default_factory=dict)
    # largest accepted miss of a hard target (in the target's unit) when the hard targets are out of reach within
    # the lever bounds; the solution is then the closest reachable one. 0: every hard target is met.
    shortfall: float = Field(default=0.0, ge=0.0)


class ReferenceDef(_Model):
    label: Text
    pi: float = 0.0  # policy intensity of the reference run (0: BAU)


class DegreeDays(_Model):
    """A degree-day trajectory of the SD model taken from the climate driver: anchor value plus the member's change
    since the anchor year; `reference` the trajectory the energy rows refer to (e.g. the MAED-City path)."""

    column: str  # column of the climate driver
    anchor: dict[int, float]  # {year: value} the member's change is added to
    reference: dict[int, float]  # trajectory the energy rows were built with
    services_share: float = 0.0  # heating only: share of the service rows that is space heating


class RainScale(_Model):
    """Design rain of the flooding submodel: the member's heavy-precipitation indicator relative to the anchor year
    scales the city's design event (FloodingConfig.rain_scale)."""

    column: str  # driver column, e.g. rx3day
    anchor: int = 2019


class PerCapita(_Model):
    """Per-capita values on a population of its own (e.g. the energy model's, where the mobility model uses another
    area): `<quantity>_per_capita` = quantity x 1000 / population (kt -> t, GWh -> MWh per inhabitant); the population
    is interpolated linearly between the given years and reported as `population_per_capita`."""

    population: dict[int, float]
    quantities: list[str]


class ClimateDef(_Model):
    """Climate option and band. Without `driver`, the band runs over every choice of `option` (city hooks apply the
    member). With `driver` (csv of knowing_dash.climate), the option is built from the driver's members plus a
    reference choice (the city's own climate assumptions, unchanged), and the package applies the member: heating
    and cooling degree days and indicators joined to the results. `series`: quantities of the band ("all": every
    chart quantity)."""

    option: str | None = None
    series: Literal["all"] | list[str] = "all"
    driver: str | None = None  # relative to the configuration file
    label: Text = Field(default_factory=lambda: {"en": "Climate member"})
    help: Text = Field(default_factory=dict)  # tooltip of the climate option
    reference_label: Text = Field(default_factory=lambda: {"en": "reference"})
    indicator_member: str | None = None  # member whose indicators the reference choice shows ("gcm/ssp")
    hdd: DegreeDays | None = None
    cdd: DegreeDays | None = None
    rain: RainScale | None = None  # off: the flooding submodel keeps its design event
    # flooding submodel in risk-table mode: emission path of the member -> future climate of the risk table (a
    # climate code or a mix {code: share}, FloodingConfig.risk_climate_future); empty: off
    flood_risk: dict[str, str | dict[str, float]] = Field(default_factory=dict)
    indicators: dict[str, str] = Field(default_factory=dict)  # result quantity -> driver column


class MarkerDef(_Model):
    """A year marked by a vertical line on the charts of the given quantities."""

    year: int
    label: Text
    quantities: list[str]
    help: Text = Field(default_factory=dict)


class ExternalSeriesDef(_Model):
    """Values of another model or source on the chart of a quantity, for comparison only: a csv with a column `year`
    and the value column; the label names the source and its accounting."""

    quantity: str
    file: str  # csv, relative to the configuration file (or `sd_model:<path>` inside the SD model)
    column: str
    label: Text
    help: Text = Field(default_factory=dict)
    dash: str = "dot"
    symbol: str = "square-open"  # marker symbol
    hidden: bool = False  # True: listed in the legend, shown after a click on it


class RangeFigureDef(_Model):
    """Chart of another model's results that does not depend on the run: per item a range from column `start` to
    column `end` (dumbbell), one panel per value of `panel` (e.g. city), optional `note` column in the hover text."""

    kind: Literal["range"] = "range"
    file: str  # csv, relative to the configuration file (or `sd_model:<path>` inside the SD model)
    title: Text
    unit: Text = Field(default_factory=dict)
    item: str = "item"
    start: str
    end: str
    start_label: Text
    end_label: Text
    panel: str | None = None
    panel_labels: dict[str, Text] = Field(default_factory=dict)  # panel value -> title; order of the panels
    item_labels: dict[str, Text] = Field(default_factory=dict)
    note: str | None = None  # column shown in the hover text
    note_label: Text = Field(default_factory=dict)
    source: Text = Field(default_factory=dict)  # shown under the chart


class LogoDef(_Model):
    """Image at the right of the title row (regsim D77)."""

    file: str  # relative to the configuration file, else to knowing_dash/assets (e.g. ait_logo.svg)
    alt: Text = Field(default_factory=dict)
    height: int = 40  # pixels
    href: str | None = None  # link opened on a click


class CityDashboard(_Model):
    schema_version: Literal[1] = SCHEMA_VERSION
    city: str  # name of the city in the SD model
    title: Text
    description: Text = Field(default_factory=dict)  # one or two sentences under the title
    languages: list[str] = Field(default_factory=lambda: ["en"])
    hook: str | None = None  # python file with city hooks, relative to the configuration file
    pi: float = 1.0  # policy intensity of the strategy runs
    sectors: dict[str, Text] = Field(default_factory=dict)  # lever sectors and chart titles
    levers: list[LeverDef] = Field(default_factory=list)
    options: list[OptionDef] = Field(default_factory=list)
    response_bands: list[str] = Field(default_factory=list)
    # lever factors of the response band ends (json of knowing_dash.response); empty: a city hook applies the band
    response_band_file: str | None = None
    climate: ClimateDef = Field(default_factory=ClimateDef)
    # heat-health submodel: name of a HeatHealthConfig in the SD model's city_config (e.g.
    # SOUTH_WESTPHALIA_HEAT_HEALTH), switched on for this dashboard; None: off. A climate member is applied to it too.
    heat_health: str | None = None
    flooding: str | None = None  # FloodingConfig of the SD model city_config, off by default
    microclimate: str | None = None  # MicroclimateConfig of the SD model, replaces the city's; off by default
    per_capita: PerCapita | None = None  # off by default
    targets: list[TargetDef] | TargetsFromStrategy = Field(default_factory=list)
    pathways: list[SeriesDef] = Field(default_factory=list)
    stacks: dict[str, list[SeriesDef]] = Field(default_factory=dict)
    lines: dict[str, list[SeriesDef]] = Field(default_factory=dict)
    stacked_lines: list[str] = Field(default_factory=list)
    help: dict[str, Text] = Field(default_factory=dict)
    facets: list[FacetDef] = Field(default_factory=list)
    tags: dict[str, dict[str, str | list[str]]] = Field(default_factory=dict)
    presets: dict[str, PresetDef] = Field(default_factory=dict)
    references: dict[str, ReferenceDef] = Field(default_factory=dict)
    data_gaps: str | None = None  # csv, relative to the configuration file
    markers: list[MarkerDef] = Field(default_factory=list)  # years marked on charts
    external_series: list[ExternalSeriesDef] = Field(default_factory=list)  # other sources on charts
    context_figures: dict[str, RangeFigureDef] = Field(default_factory=dict)  # charts of other models' results
    logo: LogoDef | None = None  # image at the right of the title row, off by default; DASH_LOGO=off hides it

    @classmethod
    def load(cls, path: str | Path) -> CityDashboard:
        data = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
        return cls.model_validate(data)

    def dump(self, path: str | Path) -> None:
        data = self.model_dump(mode="json", exclude_defaults=False)
        Path(path).write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=120), encoding="utf-8")
