# City dashboard image (one city per container): the SD model and regsim at the commits pinned in requirements.txt.
#   docker build -t knowing-dash .
#   docker run -p 8050:8050 -e DASH_URL_PREFIX=/knowing/tallinn/ knowing-dash
# Settings: DASH_CITY_CONFIG (default Tallinn), DASH_URL_PREFIX (sub-path behind the proxy), DASH_WORKERS, DASH_LANG.
FROM python:3.12-slim

RUN useradd --create-home --uid 1000 app
WORKDIR /srv

# dependencies first (cached unless requirements.txt changes); the SD model and regsim at the commits pinned in
# requirements.txt, fetched as GitHub archives (no git in the image)
COPY requirements.txt /srv/knowing-city-dashboards/requirements.txt
RUN set -e; req=/srv/knowing-city-dashboards/requirements.txt; \
    sd=$(grep -o "commit [0-9a-f]\{40\}" $req | cut -d' ' -f2); \
    regsim=$(grep -o "CollaborativeFilteringFramework.git@[0-9a-f]\{40\}" $req | cut -d@ -f2); \
    python -c "import io, sys, tarfile, urllib.request; \
url = 'https://github.com/martnzach-wq/KNOWING-integrated-SD-model/archive/' + sys.argv[1] + '.tar.gz'; \
tarfile.open(fileobj=io.BytesIO(urllib.request.urlopen(url).read())).extractall('/srv', filter='data')" "$sd"; \
    mv /srv/KNOWING-integrated-SD-model-$sd /srv/knowing-integrated-sd-model; \
    pip install --no-cache-dir -r $req gunicorn; \
    pip install --no-cache-dir --no-deps \
      "regsim @ https://github.com/martnzach-wq/CollaborativeFilteringFramework/archive/$regsim.tar.gz"

COPY . /srv/knowing-city-dashboards
RUN pip install --no-cache-dir --no-deps -e /srv/knowing-city-dashboards

WORKDIR /srv/knowing-city-dashboards
ENV KNOWING_SD_MODEL=/srv/knowing-integrated-sd-model \
    DASH_CITY_CONFIG=cities/tallinn/dashboard.yaml \
    DASH_WORKERS=2 \
    PYTHONUNBUFFERED=1
USER app
EXPOSE 8050
HEALTHCHECK --interval=60s --timeout=10s --start-period=60s \
    CMD python -c "import os, urllib.request; urllib.request.urlopen('http://127.0.0.1:8050' + (os.environ.get('DASH_URL_PREFIX') or '/'), timeout=8)"
CMD ["gunicorn", "--workers", "1", "--threads", "4", "--timeout", "180", "--bind", "0.0.0.0:8050", "knowing_dash.wsgi:server"]
