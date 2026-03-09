# ──────────────────────────────────────────────
# Views and middleware — all in one place
# ──────────────────────────────────────────────
import os
import platform
import socket
import sys
import time
import threading

import psutil
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response


# ──────────────────────────────────────────────
# Shared state for metrics
# ──────────────────────────────────────────────
_start_time = time.time()
_request_count = 0
_request_count_lock = threading.Lock()


# ──────────────────────────────────────────────
# Middleware — counts every incoming request
# ──────────────────────────────────────────────
class RequestCounterMiddleware:
    """Simple middleware that increments a global request counter."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        global _request_count
        with _request_count_lock:
            _request_count += 1
        return self.get_response(request)


# ──────────────────────────────────────────────
# Helper — resolve the host's real network IP
# ──────────────────────────────────────────────
def _get_ip():
    """UDP socket trick: connect to 8.8.8.8 to discover the local IP
    without actually sending any traffic."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"


# ──────────────────────────────────────────────
# Root — returns the host's IP address
# ──────────────────────────────────────────────
@api_view(["GET"])
def root(request):
    return Response({
        "hostname": socket.gethostname(),
        "ip": _get_ip(),
        "message": "IP App running on Django + DRF",
    })


# ──────────────────────────────────────────────
# Health probes — Kubernetes-friendly endpoints
# ──────────────────────────────────────────────
@api_view(["GET"])
def health(request):
    return Response({"status": "ok"})


# ──────────────────────────────────────────────
# Ping — plain-text pong
# ──────────────────────────────────────────────
@api_view(["GET"])
def ping(request):
    return HttpResponse("pong\n", content_type="text/plain")


# ──────────────────────────────────────────────
# Metrics — Prometheus-style plain text
# ──────────────────────────────────────────────
@api_view(["GET"])
def metrics(request):
    uptime = time.time() - _start_time
    cpu = psutil.cpu_percent(interval=0)
    mem = psutil.virtual_memory().used

    body = (
        f"http_requests_total {_request_count}\n"
        f"cpu_usage_percent {cpu}\n"
        f"memory_usage_bytes {mem}\n"
        f"uptime_seconds {uptime:.2f}\n"
    )
    return HttpResponse(body, content_type="text/plain")


# ──────────────────────────────────────────────
# Info — build and runtime metadata
# ──────────────────────────────────────────────
@api_view(["GET"])
def info(request):
    return Response({
        "app": "ip-app-python-django-drf",
        "version": "1.4.2",
        "commit": "a3f22b9",
        "buildTime": "2026-03-05",
        "python": platform.python_version(),
        "platform": sys.platform,
        "arch": platform.machine(),
        "env": os.environ.get("APP_ENV", os.environ.get("ENV", "development")),
    })
