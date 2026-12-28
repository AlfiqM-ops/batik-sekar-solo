from django.conf import settings
from django.db import models


class Kategori(models.Model):
    nama = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nama


class Berita(models.Model):
    judul = models.CharField(max_length=200)
    isi = models.TextField()
    kategori = models.ForeignKey(Kategori, on_delete=models.PROTECT)
    penulis = models.ForeignKey(settings.AUTH_USER_MODEL,
                                on_delete=models.CASCADE)
    dibuat = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-dibuat"]

    def __str__(self):
        return self.judul