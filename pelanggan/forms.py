from django import forms
from .models import Pelanggan


class PelangganForm(forms.ModelForm):

    class Meta:

        model = Pelanggan

        fields = [
            "nama",
            "alamat",
            "no_hp",
            "email",
        ]

        widgets = {

            "nama": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "alamat": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3
                }
            ),

            "no_hp": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "email": forms.EmailInput(
                attrs={
                    "class": "form-control"
                }
            ),

        }