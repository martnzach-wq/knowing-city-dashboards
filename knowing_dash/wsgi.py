"""WSGI entry of a city dashboard for a production server (gunicorn), e.g.

    DASH_CITY_CONFIG=cities/tallinn/dashboard.yaml gunicorn --workers 1 --threads 4 knowing_dash.wsgi:server

One gunicorn worker: the process holds the model and the cache of runs; threads serve the users, DASH_WORKERS
processes compute lever contributions and bands. Settings as knowing_dash.app (KNOWING_SD_MODEL, DASH_LANG,
DASH_URL_PREFIX, DASH_WORKERS).
"""

import os

from knowing_dash.app import create_app

if __name__ != "__mp_main__":  # worker processes started by "spawn" import this module without the app
    adapter, app = create_app(os.environ.get("DASH_CITY_CONFIG", "cities/tallinn/dashboard.yaml"))
    server = app.server
