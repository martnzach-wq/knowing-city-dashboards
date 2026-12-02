"""A lever at multiple m in natural units (the caption under each slider)."""

from __future__ import annotations

import re

from knowing_dash.schema import LeverDef

TEXT = {
    "target_year": {"de": "Zieljahr {y}", "en": "target year {y}"},
    "no_expansion": {"de": "kein weiterer Umbau (Referenz)", "en": "no further change (reference)"},
    "after_2100": {"de": "Zieljahr nach 2100", "en": "target year after 2100"},
    "faster": {
        "de": "{level}; Pfad {m}-mal so schnell (Stand {end} schon {y})",
        "en": "{level}; path {m} times as fast ({end} state in {y})",
    },
    "share_path": {
        "de": "{p} % des Wegs vom Referenz- zum Strategiepfad (Strategie: {level})",
        "en": "{p} % of the way from the reference to the strategy path (strategy: {level})",
    },
    "share_level": {
        "de": "{p} % des Strategie-Niveaus (Strategie: {level})",
        "en": "{p} % of the strategy level (strategy: {level})",
    },
    "reference": {"de": "Referenz, ohne die Maßnahme", "en": "reference, without the measure"},
    "reference_path": {"de": "Referenzpfad", "en": "reference path"},
}
_FIELD = re.compile(r"\{(-?[\d.]+)(?::(-?[\d.]+))?\}")


def _t(key: str, lang: str) -> str:
    d = TEXT[key]
    return d.get(lang) or d["en"]


def _pick(text: dict, lang: str) -> str:
    return text.get(lang) or text.get("en") or next(iter(text.values()), "")


def _fmt(v: float, decimals: int, lang: str) -> str:
    if abs(v) < 10 and decimals == 0 and abs(v - round(v)) > 0.05:
        decimals = 1  # small values keep one decimal
    s = f"{v:,.{decimals}f}"
    return s.translate(str.maketrans({",": ".", ".": ","})) if lang == "de" else s


def fill(template: str, m: float, lang: str) -> str:
    """The template at multiple m: {a} -> m × a, {r:a} -> r + m × (a - r)."""

    def one(match: re.Match) -> str:
        ref, val = (match.group(1), match.group(2)) if match.group(2) else ("0", match.group(1))
        decimals = len(val.split(".")[1]) if "." in val else 0
        return _fmt(float(ref) + m * (float(val) - float(ref)), decimals, lang)

    return _FIELD.sub(one, template)


def level_text(lv: LeverDef, m: float, lang: str) -> str:
    f = lv.level_format
    if f.kind == "linear":
        unit = f.unit.get(lang) or f.unit.get("en") or ""
        return f"{f.offset + m * f.slope:,.0f} {unit}".replace(",", "." if lang == "de" else ",")
    if f.kind == "tempo":
        if m <= 0:
            return _t("no_expansion", lang)
        year = f.base + (f.stated - f.base) / m
        return _t("target_year", lang).format(y=f"{year:.0f}") if year < 2100 else _t("after_2100", lang)
    template = _pick(f.template, lang) if f.template else ""
    level = fill(template, 1.0, lang) if template else _pick(lv.level, lang)
    if f.kind == "accelerate" and m > 1:
        year = f.base + f.span / m
        return _t("faster", lang).format(level=level, m=_fmt(m, 2, lang), end=f.base + f.span, y=f"{year:.0f}")
    if template:
        return fill(template, m, lang)
    if abs(m - 1) < 1e-9:
        return level
    path = lv.effect == "exogenous path"
    if m < 1e-9:
        return _t("reference_path" if path else "reference", lang)
    return _t("share_path" if path else "share_level", lang).format(p=f"{100 * m:.0f}", level=level)
