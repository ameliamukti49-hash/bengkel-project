from django import forms
from .models import Invoice, Pembayaran


class InvoiceForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = "__all__"

        widgets = {
            "nomor_invoice": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "nama_pelanggan": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "plat_nomor": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "total": forms.NumberInput(attrs={
                "class": "form-control"
            }),

            "status": forms.Select(attrs={
                "class": "form-select"
            }),
        }


class PembayaranForm(forms.ModelForm):
    class Meta:
        model = Pembayaran
        fields = "__all__"

        widgets = {
            "invoice": forms.Select(attrs={
                "class": "form-select"
            }),

            "metode": forms.Select(attrs={
                "class": "form-select"
            }),

            "jumlah_bayar": forms.NumberInput(attrs={
                "class": "form-control"
            }),

            "keterangan": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4
            }),
        }