"""
Views: functions that handle a request and return a response.

- request: contains everything the browser sent (URL, form data, etc.)
- return: we send back HTML by rendering a template, or JSON for API.
"""

from django.http import JsonResponse
from django.shortcuts import render


def home(request):
    """
    This view runs when someone visits the root URL (/).
    It renders the template pages/home.html with optional context (variables).
    """
    context = {
        "title": "Welcome to Django!",
        "message": "You're seeing this because a URL called this view, and the view rendered a template.",
    }
    return render(request, "pages/home.html", context)


# ---------- API views (return JSON instead of HTML) ----------

def api_home(request):
    """GET /api/ - Simple API root. Only allow GET."""
    if request.method != "GET":
        return JsonResponse({"error": "Method not allowed"}, status=405)
    return JsonResponse({
        "message": "Welcome to the API",
        "endpoints": {
            "api_root": "/api/",
            "hello": "/api/hello/",
        },
    })


def api_hello(request):
    """GET /api/hello/ - Returns a greeting. Optional: ?name=YourName"""
    if request.method != "GET":
        return JsonResponse({"error": "Method not allowed"}, status=405)
    name = request.GET.get("name", "World")
    return JsonResponse({"message": f"Hello, {name}!"})
