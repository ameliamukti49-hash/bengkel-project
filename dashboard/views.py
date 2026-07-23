from django.shortcuts import render
from django.contrib.auth.decorators import login_required


@login_required
def admin_dashboard(request):

    context = {
        "title": "Dashboard Administrator",
        "jumlah_user": 12,
        "jumlah_pelanggan": 58,
        "jumlah_servis": 23,
        "jumlah_transaksi": 15,
    }

    return render(
        request,
        "dashboard/admin_dashboard.html",
        context
    )


@login_required
def advisor_dashboard(request):

    context = {
        "title": "Dashboard Service Advisor",
        "jumlah_booking": 12,
        "jumlah_pelanggan": 45,
        "servis_hari_ini": 8,
    }

    return render(
        request,
        "dashboard/advisor_dashboard.html",
        context
    )


@login_required
def mekanik_dashboard(request):

    context = {
        "title": "Dashboard Mekanik",
        "work_order": 5,
        "selesai": 13,
        "proses": 2,
    }

    return render(
        request,
        "dashboard/mekanik_dashboard.html",
        context
    )