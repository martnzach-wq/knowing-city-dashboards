"""A lever at multiple m in natural units (the caption under each slider)."""

from __future__ import annotations

from knowing_dash.schema import LeverDef

TEXT = {
    "target_year": {"de": "Zieljahr {y}", "en": "target year {y}"},
    "faster": {
        "de": "{level}; Pfad {m:.2f}× schneller (Stand {end} schon {y})",
        "en": "{level}; path {m:.2f}× faster ({end} state in {y})",
    },
}


def _t(key: str, lang: str) -> str:
    d = TEXT[key]
    return d.get(lang) or d["en"]


def _level(lv: LeverDef, lang: str) -> str:
    return lv.level.get(lang) or lv.level.get("en") or next(iter(lv.level.values()), "")


def level_text(lv: LeverDef, m: float, lang: str) -> str:
    f = lv.level_format
    if f.kind == "linear":
        unit = f.unit.get(lang) or f.unit.get("en") or ""
        return f"{f.offset + m * f.slope:,.0f} {unit}".replace(",", "." if lang == "de" else ",")
    if f.kind == "tempo":
        year = f.base + (f.stated - f.base) / m if m > 0 else float("inf")
        return _t("target_year", lang).format(y=f"{year:.0f}") if year < 2100 else "–"
    level = _level(lv, lang)
    if f.kind == "accelerate" and m > 1:
        year = f.base + f.span / m
        return _t("faster", lang).format(level=level, m=m, end=f.base + f.span, y=f"{year:.0f}")
    return f"{m:.2f} × ({level})"
