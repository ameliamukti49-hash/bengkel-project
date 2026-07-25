from django import forms
from .models import BookingServis, WorkOrder, DetailServis


class BookingServisForm(forms.ModelForm):

    class Meta:

        model = BookingServis

        fields = "__all__"


class WorkOrderForm(forms.ModelForm):

    class Meta:

        model = WorkOrder

        fields = [
            'nomor_wo',
            'mekanik'
        ]


class DetailServisForm(forms.ModelForm):

    class Meta:

        model = DetailServis

        fields = ['sparepart', 'jumlah', 'jasa']