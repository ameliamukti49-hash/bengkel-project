from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from authentication.forms import LoginForm


def login_view(request):

    # Jika sudah login, arahkan sesuai role
    if request.user.is_authenticated:

        if request.user.role == "ADMIN":
            return redirect("admin_dashboard")

        elif request.user.role == "ADVISOR":
            return redirect("advisor_dashboard")

        elif request.user.role == "MEKANIK":
            return redirect("mekanik_dashboard")

    form = LoginForm(request, data=request.POST or None)

    if request.method == "POST":

        if form.is_valid():

            user = form.get_user()
            login(request, user)

            if user.role == "ADMIN":
                return redirect("admin_dashboard")

            elif user.role == "ADVISOR":
                return redirect("advisor_dashboard")

            elif user.role == "MEKANIK":
                return redirect("mekanik_dashboard")

    return render(
        request,
        "authentication/login.html",
        {
            "form": form
        }
    )


def logout_view(request):
    logout(request)
    return redirect("login")