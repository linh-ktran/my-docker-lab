# Python web app

Flask app with Jinja templates.

The app listens on port `8080` by default. Set `MESSAGE` to change the message
shown on the page, or set `PORT` to use another port.

## Run locally

```bash
pip install -r requirements.txt
python app.py
```

Then open http://localhost:8080.

## Run in a container

Run from this `container/` folder. `python-web` is a local image name.

```bash
docker build -t python-web .
docker run -d --name python-web -p 8080:8080 python-web   # add -e MESSAGE="Hi" to change the text
docker logs -f python-web
docker rm -f python-web                                   # stop and remove
```

After changing code, CSS or templates: `docker rm -f`, then `build` and `run` again (code is copied into the image).

If port 8080 is already in use, check the other Docker engine with `docker --context default ps` /
`docker --context desktop-linux ps`, or publish another host port: `-p 8081:8080`.
