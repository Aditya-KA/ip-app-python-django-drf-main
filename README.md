<p align="center">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/django/django-plain.svg" width="120" alt="Django Logo" />
</p>

<h1 align="center">ip-app-python-django-drf</h1>

<p align="center">
  A lightweight IP address service built with Django and Django REST Framework, designed for DevOps training and container orchestration labs.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-FFD43B?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django" />
  <img src="https://img.shields.io/badge/DRF-A30000?style=for-the-badge&logo=django&logoColor=white" alt="DRF" />
  <img src="https://img.shields.io/badge/Docker-00B4D8?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/Kubernetes-9B5DE5?style=for-the-badge&logo=kubernetes&logoColor=white" alt="Kubernetes" />
  <img src="https://img.shields.io/badge/License-MIT-06D6A0?style=for-the-badge" alt="MIT License" />
</p>

---

## Endpoints

| Method | Path       | Description                        |
|--------|------------|------------------------------------|
| GET    | `/`        | Hostname, IP address, message      |
| GET    | `/healthz` | Health check                       |
| GET    | `/ready`   | Readiness probe                    |
| GET    | `/live`    | Liveness probe                     |
| GET    | `/status`  | Status check                       |
| GET    | `/ping`    | Plain-text pong                    |
| GET    | `/metrics` | Prometheus-style metrics           |
| GET    | `/info`    | Build and runtime metadata         |

---

## Quick Start

```bash
# Clone and enter the project
git clone <repo-url>
cd ip-app-python-django-drf

# Create a virtual environment and install dependencies
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run the development server
python manage.py runserver 0.0.0.0:8000
```

The app will be available at `http://localhost:8000`.

---

## Docker

```bash
# Build the image
docker build -t ip-app-django-drf .

# Run the container
docker run -d -p 8000:8000 --name ip-app-django-drf ip-app-django-drf
```

---

## Test Endpoints

```bash
curl http://localhost:8000/
curl http://localhost:8000/healthz
curl http://localhost:8000/ready
curl http://localhost:8000/live
curl http://localhost:8000/status
curl http://localhost:8000/ping
curl http://localhost:8000/metrics
curl http://localhost:8000/info
```

---

<details>
<summary><strong>Sample Responses</strong></summary>

**GET /**
```json
{
  "hostname": "devbox",
  "ip": "192.168.1.42",
  "message": "IP App running on Django + DRF"
}
```

**GET /healthz**
```json
{
  "status": "ok"
}
```

**GET /ping**
```
pong
```

**GET /metrics**
```
http_requests_total 42
cpu_usage_percent 12.5
memory_usage_bytes 1073741824
uptime_seconds 3600.00
```

**GET /info**
```json
{
  "app": "ip-app-python-django-drf",
  "version": "1.4.2",
  "commit": "a3f22b9",
  "buildTime": "2026-03-05",
  "python": "3.12.0",
  "platform": "linux",
  "arch": "x86_64",
  "env": "development"
}
```

</details>

---

## Project Structure

```
ip-app-python-django-drf/
├── manage.py               # Django management entry point
├── ipapp/
│   ├── __init__.py         # Package marker
│   ├── settings.py         # Project settings
│   ├── urls.py             # All URL routes
│   ├── views.py            # All view functions and middleware
│   └── wsgi.py             # WSGI application
├── requirements.txt        # Python dependencies
├── Dockerfile              # Container build instructions
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

---

## What is \_\_pycache\_\_?

When Python imports a module it compiles the source to bytecode and caches it in a `__pycache__/` directory. These `.pyc` files make subsequent imports faster. They are safe to delete and should never be committed to version control (hence the `.gitignore` entry). If you see `__pycache__/` appear locally, that is completely normal.

---

## Environment Variables

| Variable            | Default       | Description                                      |
|---------------------|---------------|--------------------------------------------------|
| `PORT`              | `8000`        | Port the server listens on                       |
| `APP_ENV`           | `development` | Set to `production` to disable Django debug mode |
| `DJANGO_SECRET_KEY` | (dev default) | Secret key used by Django for cryptographic signing |

---

## Python Packaging

This project uses a flat layout with a single `ipapp` package. Dependencies are declared in `requirements.txt` and installed with pip. For production deployments, consider pinning exact versions:

```bash
pip freeze > requirements.txt
```

For container builds the `Dockerfile` already runs `pip install --no-cache-dir` to keep the image small. No wheel or sdist packaging is needed for this service — it runs directly via `manage.py`.

---

<p align="center">
  Built for learning. Ship it, break it, fix it, repeat.
</p>
