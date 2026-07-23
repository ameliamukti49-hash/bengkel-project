from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from authentication.models import User
from authentication.forms import UserForm
from authentication.decorators import admin_required


@login_required
@admin_required
def user_list(request):
    users = User.objects.all().order_by("id")

    return render(
        request,
        "authentication/user_list.html",
        {
            "users": users
        }
    )

@login_required
@admin_required
def user_list(request):
    return HttpResponse("HALAMAN USER LIST BERHASIL DIBUKA")

@login_required
@admin_required
def user_create(request):

    form = UserForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect("user_list")

    return render(
        request,
        "authentication/user_form.html",
        {
            "form": form,
            "title": "Tambah User"
        }
    )


@login_required
@admin_required
def user_update(request, pk):

    user = get_object_or_404(User, pk=pk)

    form = UserForm(
        request.POST or None,
        instance=user
    )

    if form.is_valid():
        form.save()
        return redirect("user_list")

    return render(
        request,
        "authentication/user_form.html",
        {
            "form": form,
            "title": "Edit User"
        }
    )


@login_required
@admin_required
def user_delete(request, pk):

    user = get_object_or_404(User, pk=pk)

    if request.method == "POST":
        user.delete()
        return redirect("user_list")

    return render(
        request,
        "authentication/user_delete.html",
        {
            "user": user
        }
    )