from django.shortcuts import redirect
from functools import wraps

def admin_required(view_func):

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if request.user.role != "ADMIN":
            return redirect("login")

        return view_func(request, *args, **kwargs)

    return wrapper