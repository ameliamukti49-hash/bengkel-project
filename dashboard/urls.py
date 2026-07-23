from django.urls import path
from .views import (
    admin_dashboard,
    advisor_dashboard,
    mekanik_dashboard,
)

urlpatterns = [
    path(
        "admin/",
        admin_dashboard,
        name="admin_dashboard",
    ),

    path(
        "advisor/",
        advisor_dashboard,
        name="advisor_dashboard",
    ),

    path(
        "mekanik/",
        mekanik_dashboard,
        name="mekanik_dashboard",
    ),
]