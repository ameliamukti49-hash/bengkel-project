from django.urls import path

from .views import (
    pelanggan_list,
    pelanggan_create,
    pelanggan_update,
    pelanggan_delete,
)

urlpatterns = [

    path(
        "",
        pelanggan_list,
        name="pelanggan_list"
    ),

    path(
        "add/",
        pelanggan_create,
        name="pelanggan_create"
    ),

    path(
        "edit/<int:pk>/",
        pelanggan_update,
        name="pelanggan_update"
    ),

    path(
        "delete/<int:pk>/",
        pelanggan_delete,
        name="pelanggan_delete"
    ),

]