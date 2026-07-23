from django.contrib import admin
from .models import Pelanggan


@admin.register(Pelanggan)
class PelangganAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "nama",
        "no_hp",
        "email",
        "tanggal_daftar",
    )

    search_fields = (
        "nama",
        "no_hp",
        "email",
    )

    list_filter = (
        "tanggal_daftar",
    )

    ordering = (
        "id",
    )