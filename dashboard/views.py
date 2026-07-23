from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from authentication.models import User
from pelanggan.models import Pelanggan


@login_required
def admin_dashboard(request):

    jumlah_user = User.objects.count()

    jumlah_admin = User.objects.filter(
        role="ADMIN"
    ).count()

    jumlah_advisor = User.objects.filter(
        role="ADVISOR"
    ).count()

    jumlah_mekanik = User.objects.filter(
        role="MEKANIK"
    ).count()

    jumlah_pelanggan = Pelanggan.objects.count()

    context = {

        "title": "Dashboard Administrator",

        "jumlah_user": jumlah_user,

        "jumlah_admin": jumlah_admin,

        "jumlah_advisor": jumlah_advisor,

        "jumlah_mekanik": jumlah_mekanik,

        "jumlah_pelanggan": jumlah_pelanggan,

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

    }

    return render(
        request,
        "dashboard/mekanik_dashboard.html",
        context
    )