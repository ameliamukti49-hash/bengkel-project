from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from authentication.models import User

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Username",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Masukkan Username"
        })
    )

class UserForm(UserCreationForm):

    class Meta:
        model = User

        fields = [
            "username",
            "nama_lengkap",
            "role",
            "email",
            "no_hp",
            "alamat",
            "password1",
            "password2",
        ]

    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Masukkan Password",
            "id": "password"
        })
    )