from django.db import models

class BookingServis(models.Model):

    STATUS_CHOICES = [
        ('Menunggu', 'Menunggu'),
        ('Diproses', 'Diproses'),
        ('Menunggu Sparepart', 'Menunggu Sparepart'),
        ('Selesai', 'Selesai'),
        ('Diambil', 'Diambil'),
    ]

    pelanggan = models.CharField(max_length=100)

    kendaraan = models.CharField(max_length=100)

    no_polisi = models.CharField(max_length=20)

    tanggal = models.DateField()

    keluhan = models.TextField()

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Menunggu'
    )

    def __str__(self):
        return self.pelanggan


class WorkOrder(models.Model):

    STATUS_CHOICES = [
        ('Menunggu', 'Menunggu'),
        ('Diproses', 'Diproses'),
        ('Menunggu Sparepart', 'Menunggu Sparepart'),
        ('Selesai', 'Selesai'),
        ('Diambil', 'Diambil')
    ]

    booking = models.ForeignKey(
        BookingServis,
        on_delete=models.CASCADE
    )

    nomor_wo = models.CharField(max_length=20)

    mekanik = models.CharField(max_length=100)

    diagnosa = models.TextField(blank=True)

    tindakan = models.TextField(blank=True)

    status = models.CharField(max_length=30,choices=STATUS_CHOICES,default='Menunggu')

    tanggal_dibuat = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nomor_wo

    @property
    def total_biaya(self):
        total = 0

        for detail in self.detailservis_set.all():
            total += detail.subtotal

        return total
    

class Sparepart(models.Model):

    nama_sparepart = models.CharField(max_length=100)

    stok = models.IntegerField(default=0)

    harga = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    def __str__(self):
        return self.nama_sparepart

class DetailServis(models.Model):

    workorder = models.ForeignKey(
        WorkOrder,
        on_delete=models.CASCADE
    )

    sparepart = models.ForeignKey(
        Sparepart,
        on_delete=models.CASCADE,
        null = True,
        blank=True
    )

    jumlah = models.IntegerField()

    jasa = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    @property
    def harga(self):
        return self.sparepart.harga

    @property
    def subtotal(self):
        return (self.jumlah * self.sparepart.harga) + self.jasa