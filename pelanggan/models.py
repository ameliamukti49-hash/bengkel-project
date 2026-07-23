from django.db import models


class Pelanggan(models.Model):
    nama = models.CharField(
        max_length=100
    )

    alamat = models.TextField()

    no_hp = models.CharField(
        max_length=15
    )

    email = models.EmailField(
        blank=True,
        null=True
    )

    tanggal_daftar = models.DateField(
        auto_now_add=True
    )

    def __str__(self):
        return self.nama

    class Meta:
        verbose_name = "Pelanggan"
        verbose_name_plural = "Data Pelanggan"
        ordering = ["nama"]