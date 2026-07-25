from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    path(
        "admin/",
        admin.site.urls
    ),

    path(
        "",
        include("authentication.urls")
    ),

    path(
        "dashboard/",
        include("dashboard.urls")
    ),

    path(
        "pelanggan/",
        include("pelanggan.urls")
    ),

    path(
        "transaksi/",
        include("transaksi.urls")
    ),

    path(
        "servis/",
        include("servis.urls")
    ),

]