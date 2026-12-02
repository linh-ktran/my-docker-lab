# 02 - Docker Compose

Flask app that counts page refreshes and stores the count in Redis.
Image on Docker Hub: `linhktran/my-docker-lab:compose`.

The two services share a network, so the app reaches Redis just by using the
name `redis`. The app waits for Redis to be healthy before starting, and the
Redis data lives in the `counter-vol` volume, so the count is still there after
`docker compose down` and `up`.

## Usage

From this folder. The app runs on http://localhost:5001.

```bash
docker compose up --detach --build --wait   # returns once both containers are healthy
docker compose ps
docker compose logs -f web-fe
docker compose down                         # keeps the counter
docker compose down --volumes               # resets the counter
```

After changing code, CSS or templates, run `docker compose up --detach --build`
again. If the old CSS still shows, do a hard refresh (Ctrl+Shift+R).

## Port 5001 already in use?

My laptop has two Docker engines (Docker Desktop and snap Docker), and the
stack was sometimes still running on the other one.

```bash
docker context ls                                   # * marks the active engine
docker context show
docker --context default       ps -a                # snap Docker engine
docker --context desktop-linux ps -a                # Docker Desktop engine
ss -ltnp 'sport = :5001'                            # what is listening on 5001

# Stop the stack on both engines, then start it on the active one only
docker --context default       compose down --volumes
docker --context desktop-linux compose down --volumes
docker compose up --detach --build

docker context use default                          # switch engine (or: desktop-linux)
```

Or just change `published: 5001` in `compose.yaml` to a free port.
