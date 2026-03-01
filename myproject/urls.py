"""
Main URL configuration (the "router" for the whole site).

- urlpatterns: list of URL routes.
- path('') means the root URL (e.g. http://127.0.0.1:8000/).
- include() forwards matching URLs to an app's urls.py.
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    # Send all other URLs to the "pages" app
    path("", include("pages.urls")),
]
