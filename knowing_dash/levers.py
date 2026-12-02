"""Built-in lever mechanisms: a lever as a multiple m of its pathway level in the SD model configuration.

Used by cities whose levers are described in `LeverDef.apply`; a city hook `configure` replaces this.
"""

from __future__ import annotations


def configure(adapter, multipliers: dict, options: dict):
    unknown = [lv.key for lv in adapter.cfg.levers if not lv.apply]
    if unknown:
        raise ValueError(f"levers without a built-in mechanism and no hook `configure`: {unknown}")
    raise NotImplementedError("built-in lever mechanisms follow with the first city that uses them")
