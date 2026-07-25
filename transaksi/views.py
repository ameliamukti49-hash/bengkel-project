from django.http import HttpResponse
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas

from decimal import Decimal

from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .models import Invoice, Pembayaran
from .forms import InvoiceForm, PembayaranForm

# ==========================================
# UPDATE STATUS INVOICE
# ==========================================

def update_status_invoice(invoice):

    total_bayar = sum(
        pembayaran.jumlah_bayar
        for pembayaran in invoice.pembayaran.all()
    )

    if total_bayar <= Decimal("0"):
        invoice.status = "BELUM_BAYAR"

    elif total_bayar < invoice.total:
        invoice.status = "DP"

    else:
        invoice.status = "LUNAS"

    invoice.save()


# ==========================================
# INVOICE
# ==========================================

def daftar_invoice(request):

    q = request.GET.get("q")

    invoices = Invoice.objects.all().order_by("-tanggal")

    if q:

        invoices = invoices.filter(

            Q(nomor_invoice__icontains=q) |
            Q(nama_pelanggan__icontains=q) |
            Q(plat_nomor__icontains=q)

        )

    return render(
        request,
        "transaksi/daftar_invoice.html",
        {
            "invoices": invoices
        }
    )


def tambah_invoice(request):

    if request.method == "POST":

        form = InvoiceForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("daftar_invoice")

    else:

        form = InvoiceForm()

    return render(
        request,
        "transaksi/tambah_invoice.html",
        {
            "form": form
        }
    )


def edit_invoice(request, id):

    invoice = get_object_or_404(Invoice, id=id)

    if request.method == "POST":

        form = InvoiceForm(request.POST, instance=invoice)

        if form.is_valid():

            form.save()

            return redirect("daftar_invoice")

    else:

        form = InvoiceForm(instance=invoice)

    return render(
        request,
        "transaksi/tambah_invoice.html",
        {
            "form": form
        }
    )


def hapus_invoice(request, id):

    invoice = get_object_or_404(Invoice, id=id)

    invoice.delete()

    return redirect("daftar_invoice")


# ==========================================
# PEMBAYARAN
# ==========================================

def daftar_pembayaran(request):

    pembayaran = Pembayaran.objects.all().order_by("-tanggal_bayar")

    return render(
        request,
        "transaksi/daftar_pembayaran.html",
        {
            "pembayaran": pembayaran
        }
    )


def tambah_pembayaran(request):

    if request.method == "POST":

        form = PembayaranForm(request.POST)

        if form.is_valid():

            pembayaran = form.save()

            update_status_invoice(pembayaran.invoice)

            return redirect("daftar_pembayaran")

    else:

        form = PembayaranForm()

    return render(
        request,
        "transaksi/tambah_pembayaran.html",
        {
            "form": form
        }
    )


def edit_pembayaran(request, id):

    pembayaran = get_object_or_404(Pembayaran, id=id)

    if request.method == "POST":

        form = PembayaranForm(request.POST, instance=pembayaran)

        if form.is_valid():

            pembayaran = form.save()

            update_status_invoice(pembayaran.invoice)

            return redirect("daftar_pembayaran")

    else:

        form = PembayaranForm(instance=pembayaran)

    return render(
        request,
        "transaksi/tambah_pembayaran.html",
        {
            "form": form
        }
    )


def hapus_pembayaran(request, id):

    pembayaran = get_object_or_404(Pembayaran, id=id)

    invoice = pembayaran.invoice

    pembayaran.delete()

    update_status_invoice(invoice)

    return redirect("daftar_pembayaran")

from django.db.models import Sum

def dashboard_transaksi(request):
    total_invoice = Invoice.objects.count()

    total_lunas = Invoice.objects.filter(
        status="LUNAS"
    ).count()

    total_dp = Invoice.objects.filter(
        status="DP"
    ).count()

    total_belum = Invoice.objects.filter(
        status="BELUM_BAYAR"
    ).count()

    total_pendapatan = (
        Invoice.objects.filter(status="LUNAS")
        .aggregate(total=Sum("total"))["total"] or 0
    )

    invoice_terbaru = (
        Invoice.objects
        .order_by("-tanggal", "-id")[:5]
    )

    context = {
        "total_invoice": total_invoice,
        "total_lunas": total_lunas,
        "total_dp": total_dp,
        "total_belum": total_belum,
        "total_pendapatan": total_pendapatan,
        "invoice_terbaru": invoice_terbaru,
    }

    return render(
        request,
        "transaksi/dashboard.html",
        context,
    )

def cetak_invoice_pdf(request, id):
    invoice = get_object_or_404(Invoice, id=id)

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = (
        f'attachment; filename="Invoice_{invoice.nomor_invoice}.pdf"'
    )

    p = canvas.Canvas(response)

    p.setFont("Helvetica-Bold", 16)
    p.drawString(2 * cm, 27 * cm, "INVOICE BENGKEL")

    p.setFont("Helvetica", 12)
    p.drawString(2 * cm, 25.8 * cm, f"No Invoice : {invoice.nomor_invoice}")
    p.drawString(2 * cm, 25.0 * cm, f"Nama       : {invoice.nama_pelanggan}")
    p.drawString(2 * cm, 24.2 * cm, f"Plat Nomor : {invoice.plat_nomor}")
    p.drawString(
        2 * cm,
        23.4 * cm,
        f"Tanggal    : {invoice.tanggal.strftime('%d-%m-%Y')}",
    )
    p.drawString(
        2 * cm,
        22.2 * cm,
        f"Status Pembayaran : {invoice.status}",
    )

    total = f"Rp {invoice.total:,.0f}".replace(",", ".")
    p.setFont("Helvetica-Bold", 13)
    p.drawString(2 * cm, 20.8 * cm, f"Total : {total}")

    p.showPage()
    p.save()

    return response

# ==========================================
# DETAIL TRANSAKSI
# ==========================================

def detail_invoice(request, id):

    invoice = get_object_or_404(
        Invoice,
        id=id
    )

    pembayaran = Pembayaran.objects.filter(
        invoice=invoice
    ).order_by("-tanggal_bayar")

    total_dibayar = sum(
        p.jumlah_bayar
        for p in pembayaran
    )

    sisa = invoice.total - total_dibayar

    context = {
        "invoice": invoice,
        "pembayaran": pembayaran,
        "total_dibayar": total_dibayar,
        "sisa": sisa,
    }

    return render(
        request,
        "transaksi/detail_invoice.html",
        context,
    )