# Simple counter-app for demonstrating Docker Compose
Flask app that displays an image and counts page refreshes in Redis backend.

**Pre-built image:** [Docker Hub](https://hub.docker.com/r/linhktran/my-docker-lab) **tag:** `compose2023`

## Usage

Run from this `compose/` folder. App is served on http://localhost:5001.

```bash
docker compose up --detach            # start in background
docker compose up                     # start attached (logs in terminal, Ctrl+C to stop)
docker compose ps                     # list the stack's containers
docker compose logs -f web-fe         # follow app logs
docker compose down                   # stop and remove containers + network
```

## Clean rebuild (after changing code, CSS or templates)

The `counter-vol` volume is mounted over `/app`, so it keeps the old code even after a rebuild.
Remove it, then rebuild the image:

```bash
docker compose down --volumes --rmi local   # remove containers, network, volume and built image
docker compose up --detach --build          # rebuild image and start
```

Hard-refresh the browser (Ctrl+Shift+R) if the old CSS is still cached.

## Troubleshooting: `port 5001 ... address already in use`

This machine has two Docker engines (Docker Desktop and snap Docker). The stack may still be running on the other one.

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

Alternative: change `published: 5001` in `compose.yaml` to a free port.
