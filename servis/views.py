from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import BookingServisForm, WorkOrderForm, DetailServisForm

def booking_list(request):

    bookings = BookingServis.objects.all()

    return render(request,
                  'servis/booking_list.html',
                  {'bookings': bookings})


def booking_create(request):

    form = BookingServisForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('booking_list')

    return render(request,
                  'servis/booking_form.html',
                  {'form': form})


def workorder_list(request):

    workorders = WorkOrder.objects.all()

    return render(request,
                  'servis/workorder_list.html',
                  {'workorders': workorders})

def workorder_detail(request, id):
    workorder = get_object_or_404(WorkOrder, id=id)

    return render(
        request,
        'servis/workorder_detail.html',
        {
            'workorder': workorder
        }
    )


def workorder_create(request, id):

    booking = get_object_or_404(BookingServis, id=id)

    form = WorkOrderForm(request.POST or None)

    if form.is_valid():

        workorder = form.save(commit=False)

        workorder.booking = booking

        workorder.save()

        return redirect('workorder_list')

    return render(
        request,
        'servis/workorder_form.html',
        {
            'form': form,
            'booking': booking
        }
    )


def penugasan_mekanik(request, id):

    workorder = get_object_or_404(WorkOrder, id=id)

    if request.method == "POST":

        print(request.POST)
        print(request.POST.get("status"))

        workorder.status = request.POST.get("status")

        workorder.diagnosa = request.POST.get("diagnosa")

        workorder.tindakan = request.POST.get("tindakan")

        workorder.save()

        return redirect("detail_servis_create", id=workorder.id)

    return render(
        request,
        "servis/penugasan_mekanik.html",
        {
            "workorder": workorder
        }
    )

def detail_servis(request, id):
    servis = get_object_or_404(BookingServis, id=id)

    print(servis)
    print(servis.id)

    return render(
        request,
        'servis/detail_servis.html',
        {
            'servis': servis
        }
    )

def riwayat_servis(request):
    riwayat = WorkOrder.objects.filter(booking__status="Diambil")

    return render(
        request,
        "servis/riwayat_servis.html",
        {
            "riwayat": riwayat
        }
    )

from .models import DetailServis

def biaya_servis(request):

    detail_servis = DetailServis.objects.all()

    total_sparepart = 0
    total_jasa = 0

    for detail in detail_servis:
        total_sparepart += detail.sparepart.harga * detail.jumlah
        total_jasa += detail.jasa

    grand_total = total_sparepart + total_jasa

    return render(
        request,
        'servis/biaya_servis.html',
        {
            'total_sparepart': total_sparepart,
            'total_jasa': total_jasa,
            'grand_total': grand_total,
        }
    )

def detail_servis_create(request, id):

    workorder = get_object_or_404(WorkOrder, id=id)

    form = DetailServisForm(request.POST or None)

    if form.is_valid():

        detail = form.save(commit=False)

        detail.workorder = workorder

        detail.save()

        return redirect('workorder_list')

    return render(
        request,
        'servis/detail_servis_form.html',
        {
            'form': form,
            'workorder': workorder
        }
    )

from django.shortcuts import get_object_or_404, redirect
from .models import BookingServis, WorkOrder

def kendaraan_diambil(request, id):
    booking = get_object_or_404(BookingServis, id=id)

    booking.status = "Diambil"
    booking.save()

    try:
        workorder = WorkOrder.objects.get(booking=booking)
        workorder.status = "Diambil"
        workorder.save()
    except WorkOrder.DoesNotExist:
        pass

    return redirect("riwayat_servis")