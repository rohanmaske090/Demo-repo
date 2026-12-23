# Demo-repo
Demo-repo

## Python web app

This repository includes a small Flask app with a home page and a health check:

- `GET /` returns a greeting.
- `GET /healthz` returns `{"status":"ok"}`.

### Run locally

```sh
python -m venv .venv
```

Activate the virtual environment, then install dependencies and start the app:

```sh
pip install -r requirements.txt
flask --app app run --host 0.0.0.0 --port 8000
```

### Run with Docker

```sh
docker build -t demo-repo .
docker run --rm -p 8000:8000 demo-repo
```

The app is available at `http://localhost:8000`. Set the `PORT` environment
variable to change the port used by the container.
