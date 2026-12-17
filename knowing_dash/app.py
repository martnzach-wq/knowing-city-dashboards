"""Start a city dashboard.

    python -m knowing_dash.app cities/<city>/dashboard.yaml        ->  http://127.0.0.1:8050

KNOWING_SD_MODEL: path of the SD model (default: ../knowing-integrated-sd-model next to this repository).
DASH_HOST, DASH_PORT, DASH_LANG (default: the first language of the city), DASH_URL_PREFIX (sub-path behind a
proxy), DASH_WORKERS (processes for the lever contributions and the climate band; 1 = none), DASH_MP_START (fork |
spawn), DASH_LOGO (off: hide the logo of the title row). Production server: knowing_dash.wsgi (gunicorn), Dockerfile, docs/deployment.md.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

from regsim.app.strategy_dash import create_strategy_app

from knowing_dash.adapter import SDAdapter

REPO = Path(__file__).resolve().parents[1]


def sd_model_path() -> str:
    return os.environ.get("KNOWING_SD_MODEL", str(REPO.parent / "knowing-integrated-sd-model"))


def create_app(config: str | Path, sd_model: str | None = None, lang: str | None = None, workers: int | None = None):
    """Adapter and Dash app of one city; returns (adapter, app)."""
    adapter = SDAdapter(
        config,
        sd_model or sd_model_path(),
        workers=int(os.environ.get("DASH_WORKERS", "4")) if workers is None else workers,
    )
    lg = lang or os.environ.get("DASH_LANG") or adapter.cfg.languages[0]
    prefix = os.environ.get("DASH_URL_PREFIX") or None  # sub-path behind a reverse proxy, e.g. /knowing/tallinn/
    return adapter, create_strategy_app(adapter, lang=lg, url_base_pathname=prefix)


def main(argv: list[str]) -> None:
    if len(argv) != 1:
        sys.exit(__doc__)
    _, app = create_app(argv[0])
    app.run(host=os.environ.get("DASH_HOST", "127.0.0.1"), port=int(os.environ.get("DASH_PORT", "8050")), debug=False)


if __name__ == "__main__":
    main(sys.argv[1:])
