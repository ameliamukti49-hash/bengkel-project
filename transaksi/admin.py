from django.contrib import admin
from .models import Invoice, Pembayaran


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = (
        'nomor_invoice',
        'nama_pelanggan',
        'plat_nomor',
        'tanggal',
        'total',
        'status',
    )

    list_filter = (
        'status',
        'tanggal',
    )

    search_fields = (
        'nomor_invoice',
        'nama_pelanggan',
        'plat_nomor',
    )


@admin.register(Pembayaran)
class PembayaranAdmin(admin.ModelAdmin):
    list_display = (
        'invoice',
        'tanggal_bayar',
        'metode',
        'jumlah_bayar',
    )

    list_filter = (
        'metode',
        'tanggal_bayar',
    )

    search_fields = (
        'invoice__nomor_invoice',
    )