from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

def home(request):
    return redirect('login')

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", include("authentication.urls")),

    path("dashboard/", include("dashboard.urls")),

    path("transaksi/", include("transaksi.urls")),
]