from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Pelanggan
from .forms import PelangganForm


@login_required
def pelanggan_list(request):

    keyword = request.GET.get("q")

    pelanggan = Pelanggan.objects.all().order_by("nama")

    if keyword:
        pelanggan = pelanggan.filter(
            nama__icontains=keyword
        )

    context = {
        "pelanggan": pelanggan,
        "keyword": keyword,
    }

    return render(
        request,
        "pelanggan/pelanggan_list.html",
        context
    )


@login_required
def pelanggan_create(request):

    form = PelangganForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect("pelanggan_list")

    context = {
        "form": form,
        "title": "Tambah Pelanggan"
    }

    return render(
        request,
        "pelanggan/pelanggan_form.html",
        context
    )


@login_required
def pelanggan_update(request, pk):

    pelanggan = get_object_or_404(
        Pelanggan,
        pk=pk
    )

    form = PelangganForm(
        request.POST or None,
        instance=pelanggan
    )

    if form.is_valid():
        form.save()
        return redirect("pelanggan_list")

    context = {
        "form": form,
        "title": "Edit Pelanggan"
    }

    return render(
        request,
        "pelanggan/pelanggan_form.html",
        context
    )


@login_required
def pelanggan_delete(request, pk):

    pelanggan = get_object_or_404(
        Pelanggan,
        pk=pk
    )

    if request.method == "POST":
        pelanggan.delete()
        return redirect("pelanggan_list")

    context = {
        "pelanggan": pelanggan
    }

    return render(
        request,
        "pelanggan/pelanggan_delete.html",
        context
    )