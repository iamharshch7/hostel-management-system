from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

def login_redirect(request):
    return redirect("login_choice")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("hostelapp.urls")),
    path("login/", login_redirect),
]
