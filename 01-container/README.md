# 01 - Single container

A small Flask page that shows the hostname of the container serving it.
Image on Docker Hub: `linhktran/my-docker-lab:container`.

It listens on port 8080. You can set `MESSAGE` to change the text on the page,
or `PORT` to use another port.

The Dockerfile installs the requirements before copying the code, so changing
the code doesn't reinstall everything. The app runs under Gunicorn as a
non-root user, and `docker ps` shows it as `(healthy)` once `/healthz` answers.

## Run locally

```bash
pip install -r requirements.txt
python app.py
```

Then open http://localhost:8080.

## Run in a container

From this folder:

```bash
docker build -t python-web .
docker run -d --name python-web -p 8080:8080 python-web   # add -e MESSAGE="Hi" to change the text
docker logs -f python-web
docker rm -f python-web
```

The code is copied into the image, so after a change you need to remove the
container, build and run again.

If port 8080 is already taken, use another one, e.g. `-p 8081:8080`. On my
laptop it was usually the other Docker engine (Docker Desktop vs snap), which
you can check with `docker --context default ps` and
`docker --context desktop-linux ps`.
