from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        'username',
        'nama_lengkap',
        'role',
        'is_active',
    )

    list_filter = (
        'role',
        'is_active',
    )

    fieldsets = UserAdmin.fieldsets + (
        (
            'Informasi Tambahan',
            {
                'fields': (
                    'nama_lengkap',
                    'role',
                    'no_hp',
                    'alamat',
                )
            },
        ),
    )