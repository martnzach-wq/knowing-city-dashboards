"""Charts of other models' results that do not depend on the run (`context_figures` of the configuration)."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from regsim.app.strategy_adapter import tr

from knowing_dash.schema import RangeFigureDef

START, END, LINE = "#8a8984", "#257de0", "#c2c2c2"


def read_table(spec: RangeFigureDef, root: Path, sd_model: str) -> pd.DataFrame:
    """The figure's csv: relative to the configuration file, or `sd_model:<path>` inside the pinned SD model."""
    path = Path(sd_model) / spec.file.split(":", 1)[1] if spec.file.startswith("sd_model:") else root / spec.file
    return pd.read_csv(path)


def range_figure(spec: RangeFigureDef, table: pd.DataFrame, lang: str):
    """Dumbbell chart: per item a line from `start` to `end`, one panel per value of `panel`."""
    import plotly.graph_objects as go
    from plotly.subplots import make_subplots

    panels = list(spec.panel_labels) or (list(dict.fromkeys(table[spec.panel])) if spec.panel else [None])
    fig = make_subplots(
        rows=len(panels),
        cols=1,
        subplot_titles=[tr(spec.panel_labels.get(p, {"en": str(p)}), lang) for p in panels] if spec.panel else None,
        vertical_spacing=0.12 if len(panels) > 1 else 0.0,
    )
    unit = tr(spec.unit, lang)
    for i, p in enumerate(panels, start=1):
        sub = table if p is None else table[table[spec.panel] == p]
        items = [tr(spec.item_labels.get(k, {"en": k}), lang) for k in sub[spec.item]]
        notes = (
            [f"<br>{tr(spec.note_label, lang)}: {v:,.1f} {unit}" for v in sub[spec.note]]
            if spec.note
            else [""] * len(sub)
        )
        for name, a, b in zip(items, sub[spec.start], sub[spec.end], strict=True):
            fig.add_trace(
                go.Scatter(
                    x=[a, b],
                    y=[name, name],
                    mode="lines",
                    line={"color": LINE, "width": 3},
                    hoverinfo="skip",
                    showlegend=False,
                ),
                row=i,
                col=1,
            )
        for col, label, colour, symbol in (
            (spec.start, spec.start_label, START, "circle-open"),
            (spec.end, spec.end_label, END, "circle"),
        ):
            fig.add_trace(
                go.Scatter(
                    x=list(sub[col]),
                    y=items,
                    mode="markers",
                    name=tr(label, lang),
                    marker={"color": colour, "size": 10, "symbol": symbol, "line": {"width": 2, "color": colour}},
                    customdata=notes,
                    hovertemplate="%{y}: %{x:,.1f} " + unit + "%{customdata}<extra>" + tr(label, lang) + "</extra>",
                    showlegend=i == 1,
                    legendgroup=col,
                ),
                row=i,
                col=1,
            )
        fig.update_xaxes(title_text=unit if i == len(panels) else None, row=i, col=1, zeroline=True)
    title = tr(spec.title, lang)
    source = tr(spec.source, lang)
    fig.update_layout(
        title={"text": title + (f"<br><sup>{source}</sup>" if source else ""), "x": 0.0},
        height=260 * len(panels) + 80,
        margin={"l": 10, "r": 10, "t": 80, "b": 40},
        legend={"orientation": "h", "y": -0.08},
        plot_bgcolor="white",
    )
    fig.update_xaxes(gridcolor="#e7e7e7")
    return fig
