from django.contrib import admin
from .models import BookingServis, WorkOrder, Sparepart, DetailServis

admin.site.register(BookingServis)
admin.site.register(WorkOrder)
admin.site.register(Sparepart)
admin.site.register(DetailServis)