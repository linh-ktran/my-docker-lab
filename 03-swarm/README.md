# 03 - Docker Swarm

Same counter app as 02, but deployed as a Swarm stack with 10 replicas. The
page also shows which replica answered, so you can see the load balancing when
you refresh. Image on Docker Hub: `linhktran/my-docker-lab:swarm`.

Updates roll out 2 replicas at a time and roll back by themselves if the new
ones fail their healthcheck. Each replica is limited to 0.25 CPU and 128 MB.
Redis stays on the manager node, because its volume only exists on that node.

## Usage

From this folder. The app runs on http://localhost:5001.

```bash
# first time only
docker swarm init --advertise-addr 127.0.0.1

# stack deploy doesn't build, so build the image first (or pull it)
docker compose -f compose.yml build

docker stack deploy --detach=false -c compose.yml counter
docker stack services counter              # should show 10/10
docker stack ps counter
docker service scale counter_web-fe=4
```

To clean up:

```bash
docker stack rm counter
docker swarm leave --force   # if you don't want a swarm on this machine anymore
```

## Notes

I use `127.0.0.1` as the advertise address so the swarm keeps working when my
laptop switches networks. The downside is that no other machine can join. For
a real multi-node swarm, use the machine's LAN IP.

`docker stack deploy` ignores `depends_on`, so the app just retries until Redis
is ready.

