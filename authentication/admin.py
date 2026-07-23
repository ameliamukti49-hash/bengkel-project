from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    list_display = (
        "username",
        "nama_lengkap",
        "role",
        "email",
        "is_staff",
    )

    fieldsets = UserAdmin.fieldsets + (
        (
            "Informasi Tambahan",
            {
                "fields": (
                    "nama_lengkap",
                    "role",
                    "no_hp",
                    "alamat",
                )
            },
        ),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Informasi Tambahan",
            {
                "fields": (
                    "nama_lengkap",
                    "role",
                    "no_hp",
                    "alamat",
                )
            },
        ),
    )