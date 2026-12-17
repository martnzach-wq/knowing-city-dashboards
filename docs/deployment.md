# Deployment on a server (Docker)

One container per city: the image holds the SD model and regsim at the commits pinned in `requirements.txt`, the
package and the city data; gunicorn serves the Dash app (`knowing_dash.wsgi`). Only public data are in the image
(rule of this repository); Vienna runs from its private repository.

## Build and start

```
git clone https://github.com/martnzach-wq/knowing-city-dashboards.git
cd knowing-city-dashboards
docker compose up -d --build          # Tallinn on 127.0.0.1:8051 (/knowing/tallinn/), South Westphalia on 8052
                                      # (/knowing/south_westphalia/), Naples on 8053 (/knowing/naples/),
                                      # Granollers on 8054 (/knowing/granollers/)
docker compose logs -f                # "Booting worker" = ready; first page after a few seconds
```

Without compose: `docker build -t knowing-dash .` and `docker run -d -p 127.0.0.1:8051:8050 -e
DASH_URL_PREFIX=/knowing/tallinn/ knowing-dash`.

| Variable | Meaning | Default |
|---|---|---|
| `DASH_CITY_CONFIG` | city configuration | `cities/tallinn/dashboard.yaml` |
| `DASH_URL_PREFIX` | sub-path under which the proxy publishes the app, with leading and trailing `/` | none (root) |
| `DASH_WORKERS` | processes for lever contributions and bands | 2 |
| `DASH_LOGO` | `off` hides the logo of the title row (configuration key `logo`) | shown where configured |
| `DASH_LANG` | page language | first language of the city |

Resources: about 300 MB memory and one core while idle, up to two cores while lever contributions or bands are
computed; the first page appears after 3–4 s, a full climate band takes about 2 s.

## Reverse proxy (external access)

The container listens only on the host (`127.0.0.1:8051`); a reverse proxy with HTTPS publishes it. nginx example,
inside the `server { listen 443 ssl; … }` block of the lab site:

```
location /knowing/tallinn/ {
    proxy_pass http://127.0.0.1:8051;          # no trailing slash: the path is passed on unchanged
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_read_timeout 180s;                   # lever contributions take a few seconds
    client_max_body_size 1m;
    limit_req zone=dash burst=40 nodelay;      # with  limit_req_zone $binary_remote_addr zone=dash:10m rate=10r/s;
}
```

One location per city (South Westphalia: `/knowing/south_westphalia/` to port 8052; Naples: `/knowing/naples/` to port
8053; Granollers: `/knowing/granollers/` to port 8054). The path in `location` and
`DASH_URL_PREFIX` must be the same. The city dashboards hold only public data, so they need no login; the rate limit protects the server from heavy use. For an access restriction (e.g. a preview for
partners), add `auth_basic` to the location.

## Update

```
git pull && docker compose up -d --build
```

A new version of the SD model or regsim enters through the pins in `requirements.txt` (rule K2), which the tests have
run against. The container restarts by itself after a reboot (`restart: unless-stopped`).

## Update on cities.ait.ac.at

To update the dashboard on the cities.ait.ac.at server, push it on our server after building:

```sh
REGISTRY_IMAGE=gitlab.ait.ac.at:5010/energy/servers/cities/knowing-city-dashboard
docker tag knowing-dash:latest $REGISTRY_IMAGE:latest
docker push $REGISTRY_IMAGE:latest
```

You might need to `docker login gitlab.ait.ac.at:5010` first.

## Repository access

The repository is private for now; the server needs read access (a deploy key) or the repository is made public. The
SD model and regsim are public and are fetched as archives during the build.
