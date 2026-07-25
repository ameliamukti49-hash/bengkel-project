from django.db import models


class Invoice(models.Model):
    STATUS_CHOICES = [
        ('BELUM_BAYAR', 'Belum Bayar'),
        ('DP', 'DP'),
        ('LUNAS', 'Lunas'),
    ]

    nomor_invoice = models.CharField(max_length=20, unique=True)
    nama_pelanggan = models.CharField(max_length=100)
    plat_nomor = models.CharField(max_length=20)
    tanggal = models.DateField(auto_now_add=True)
    total = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='BELUM_BAYAR'
    )

    def __str__(self):
        return self.nomor_invoice


class Pembayaran(models.Model):
    METODE_CHOICES = [
        ('CASH', 'Cash'),
        ('TRANSFER', 'Transfer'),
        ('QRIS', 'QRIS'),
    ]

    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE,
        related_name='pembayaran'
    )

    tanggal_bayar = models.DateField(auto_now_add=True)

    metode = models.CharField(
        max_length=20,
        choices=METODE_CHOICES
    )

    jumlah_bayar = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    keterangan = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.invoice.nomor_invoice}"