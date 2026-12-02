# My Docker Lab

[![ci](https://github.com/linh-ktran/my-docker-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/linh-ktran/my-docker-lab/actions/workflows/ci.yml)
[![Docker Hub](https://img.shields.io/badge/Docker%20Hub-linhktran%2Fmy--docker--lab-2496ED?logo=docker&logoColor=white)](https://hub.docker.com/r/linhktran/my-docker-lab)

My Docker playground. I took a small Flask app and ran it three ways, going
from a single container to a Swarm stack with 10 replicas.

| Folder | What's in it | Image tag |
|---|---|---|
| [01-container](01-container) | One Flask container | `container` |
| [02-compose](02-compose) | Flask + Redis with Docker Compose | `compose` |
| [03-swarm](03-swarm) | Same app on Docker Swarm, 10 replicas | `swarm` |

Images are on [Docker Hub](https://hub.docker.com/r/linhktran/my-docker-lab).

## How the swarm version looks

```mermaid
flowchart LR
    user([Browser]) -->|":5001"| mesh[Swarm routing mesh]
    subgraph overlay network: counter-net
        mesh --> w1[web-fe replica 1]
        mesh --> w2[web-fe replica 2]
        mesh --> wn[web-fe replica ...10]
        w1 & w2 & wn --> redis[(Redis)]
    end
    redis --- vol[[counter-vol volume]]
```

The page shows a hit counter (kept in Redis) and the hostname of the replica
that answered. Refresh a few times and the hostname changes.

## Technos

Docker, Docker Compose, Docker Swarm, Python/Flask, Gunicorn, Redis, GitHub Actions.

A few things I made sure of in the images:

- they run as a non-root user and have a healthcheck on `/healthz`
- base image and Python packages are pinned
- pip is removed from the final image (its bundled libraries were flagged by Trivy)

## Try it

I tested this with Docker Engine 29.

```bash
# one container
docker run -d -p 8080:8080 linhktran/my-docker-lab:container   # http://localhost:8080

# compose
cd 02-compose && docker compose up -d --wait                     # http://localhost:5001

# swarm
cd 03-swarm
docker swarm init --advertise-addr 127.0.0.1
docker stack deploy --detach=false -c compose.yml counter        # http://localhost:5001
```

More commands (and how to clean up) are in each folder's README.

## CI

The [workflow](.github/workflows/ci.yml) runs on every push and PR. For each
image it lints the Dockerfile with Hadolint, builds it, checks the healthcheck
passes and scans it with Trivy. It also starts the Compose stack and a
single-node swarm to check they actually work. On `main` the images get pushed
to Docker Hub as `<lab>` and `<lab>-<git sha>`.

GitHub actions are pinned to commit SHAs and Dependabot keeps them (and the
base images and pip packages) up to date.

## Notes

Things that tripped me up:

- I first had a named volume mounted over the app folder. After a rebuild the
  container still ran the old code, because the volume kept the old files. Now
  the volume only holds Redis data.
- `docker swarm init` failed on my laptop because the Wi-Fi interface had two
  IPv6 addresses. Passing `--advertise-addr` fixed it.
- `docker stack deploy` ignores `build` and `depends_on`. You have to build or
  pull the image first, and the app has to retry until Redis is up.
