from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.forms import UserCreationForm
from .models import User


class LoginForm(AuthenticationForm):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)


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