from django.urls import path
from . import views

urlpatterns = [

    # ==========================
    # DASHBOARD
    # ==========================

    path(
        "dashboard/",
        views.dashboard_transaksi,
        name="dashboard_transaksi"
    ),

    # ==========================
    # INVOICE
    # ==========================

    path(
        "",
        views.daftar_invoice,
        name="daftar_invoice"
    ),

    path(
        "tambah/",
        views.tambah_invoice,
        name="tambah_invoice"
    ),

    path(
        "edit/<int:id>/",
        views.edit_invoice,
        name="edit_invoice"
    ),

    path(
        "hapus/<int:id>/",
        views.hapus_invoice,
        name="hapus_invoice"
    ),

    # ==========================
    # DETAIL TRANSAKSI
    # ==========================

    path(
        "detail/<int:id>/",
        views.detail_invoice,
        name="detail_invoice"
    ),

    # ==========================
    # CETAK PDF
    # ==========================

    path(
        "pdf/<int:id>/",
        views.cetak_invoice_pdf,
        name="cetak_invoice_pdf"
    ),

    # ==========================
    # PEMBAYARAN
    # ==========================

    path(
        "pembayaran/",
        views.daftar_pembayaran,
        name="daftar_pembayaran"
    ),

    path(
        "pembayaran/tambah/",
        views.tambah_pembayaran,
        name="tambah_pembayaran"
    ),

    path(
        "pembayaran/edit/<int:id>/",
        views.edit_pembayaran,
        name="edit_pembayaran"
    ),

    path(
        "pembayaran/hapus/<int:id>/",
        views.hapus_pembayaran,
        name="hapus_pembayaran"
    ),

]