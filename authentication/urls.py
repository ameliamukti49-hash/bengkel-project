from django.urls import path
from authentication.views.auth_views import login_view, logout_view
from authentication.views.user_views import user_list, user_create, user_update, user_delete
from .views.user_views import *


urlpatterns = [
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
]

urlpatterns += [

    path(
        "users/",
        user_list,
        name="user_list"
    ),

    path(
        "users/add/",
        user_create,
        name="user_create"
    ),

    path(
        "users/edit/<int:pk>/",
        user_update,
        name="user_update"
    ),

    path(
        "users/delete/<int:pk>/",
        user_delete,
        name="user_delete"
    ),
]