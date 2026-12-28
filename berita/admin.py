from django.contrib import admin
from .models import Berita, Kategori

admin.site.register(Kategori)


@admin.register(Berita)
class BeritaAdmin(admin.ModelAdmin):
    list_display = ("judul", "kategori", "penulis", "dibuat")
    list_filter = ("kategori",)
    search_fields = ("judul", "isi")