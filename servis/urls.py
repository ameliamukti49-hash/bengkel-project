from django.urls import path
from . import views

urlpatterns = [

    path('', views.booking_list, name='booking_list'),

    path('booking/', views.booking_create, name='booking_create'),

    path('workorder/', views.workorder_list, name='workorder_list'),

    path('workorder/detail/<int:id>/',views.workorder_detail,name='workorder_detail'),

   path('workorder/tambah/<int:id>/', views.workorder_create, name='workorder_create'),

    path('mekanik/<int:id>/',views.penugasan_mekanik,name='mekanik'),

    path('detail/<int:id>/', views.detail_servis, name='detail_servis'),
    
    path('riwayat/', views.riwayat_servis, name='riwayat_servis'),

    path('biaya/', views.biaya_servis, name='biaya_servis'),

    path('detail-servis/tambah/<int:id>/',views.detail_servis_create, name='detail_servis_create'),

    path('diambil/<int:id>/',views.kendaraan_diambil,name='kendaraan_diambil'),
]