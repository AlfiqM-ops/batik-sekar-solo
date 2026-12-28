from django.db import migrations


def isi(apps, schema_editor):
    Kategori = apps.get_model("berita", "Kategori")
    for nama in ["Promo", "Produk Baru", "Cerita Batik", "Kegiatan"]:
        Kategori.objects.get_or_create(nama=nama)


class Migration(migrations.Migration):
    dependencies = [("berita", "0001_initial")]
    operations = [migrations.RunPython(isi, migrations.RunPython.noop)]