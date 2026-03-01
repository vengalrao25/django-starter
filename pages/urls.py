"""
URL routing for the pages app.

- path('') with empty string = the root URL (e.g. /).
- path('about/', ...) would match http://yoursite.com/about/
"""

from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    # API endpoints (return JSON)
    path("api/", views.api_home, name="api_home"),
    path("api/hello/", views.api_hello, name="api_hello"),
]
