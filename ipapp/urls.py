# ──────────────────────────────────────────────
# URL configuration — all routes in one file
# ──────────────────────────────────────────────
from django.urls import path
from ipapp import views

urlpatterns = [
    path("", views.root),
    path("healthz", views.health),
    path("ready", views.health),
    path("live", views.health),
    path("status", views.health),
    path("ping", views.ping),
    path("metrics", views.metrics),
    path("info", views.info),
]
