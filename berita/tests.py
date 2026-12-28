from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse
from .models import Berita, Kategori


class BeritaCRUDTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.penulis = User.objects.create_user(username="penulis", password="uji-aman-123")
        cls.lain = User.objects.create_user(username="lain", password="uji-aman-123")
        cls.staff = User.objects.create_user(username="staff", is_staff=True)
        cls.kategori = Kategori.objects.create(nama="Kategori Uji")
        cls.berita = Berita.objects.create(
            judul="Berita Awal", isi="Isi berita", kategori=cls.kategori, penulis=cls.penulis
        )

    def setUp(self):
        self.create_url = reverse("berita:create")
        self.update_url = reverse("berita:update", args=[self.berita.pk])
        self.delete_url = reverse("berita:delete", args=[self.berita.pk])
        self.detail_url = reverse("berita:detail", args=[self.berita.pk])
        self.list_url = reverse("berita:list")
        self.data = {"judul": "Berita Baru", "kategori": self.kategori.pk, "isi": "Isi baru"}

    def test_daftar_detail_publik(self):
        response = self.client.get(self.list_url)
        self.assertContains(response, self.berita.judul)
        self.assertNotContains(response, self.create_url)
        response = self.client.get(self.detail_url)
        self.assertContains(response, self.berita.isi)
        self.assertNotContains(response, self.update_url)
        self.assertNotContains(response, self.delete_url)

    def test_tamu_diarahkan_login(self):
        for url in (self.create_url, self.update_url, self.delete_url):
            for method in (self.client.get, self.client.post):
                with self.subTest(url=url, method=method.__name__):
                    self.assertRedirects(method(url), reverse("login") + "?next=" + url)
        self.assertTrue(Berita.objects.filter(pk=self.berita.pk).exists())

    def test_tambah_berita(self):
        self.client.force_login(self.penulis)
        self.assertContains(self.client.get(self.list_url), self.create_url)
        self.assertEqual(self.client.get(self.create_url).status_code, 200)
        response = self.client.post(
            self.create_url, {**self.data, "penulis": self.lain.pk}, follow=True
        )
        self.assertRedirects(response, self.list_url)
        self.assertContains(response, "Berita berhasil ditambahkan.")
        self.assertEqual(Berita.objects.get(judul="Berita Baru").penulis, self.penulis)

    def test_form_kosong_ditolak(self):
        self.client.force_login(self.penulis)
        response = self.client.post(self.create_url, {})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors)
        self.assertEqual(Berita.objects.count(), 1)

    def test_penulis_bisa_ubah(self):
        self.client.force_login(self.penulis)
        self.assertContains(self.client.get(self.detail_url), self.update_url)
        self.assertEqual(self.client.get(self.update_url).status_code, 200)
        response = self.client.post(
            self.update_url, {**self.data, "penulis": self.lain.pk}, follow=True
        )
        self.assertRedirects(response, self.list_url)
        self.assertContains(response, "Berita berhasil diperbarui.")
        self.berita.refresh_from_db()
        self.assertEqual(self.berita.judul, "Berita Baru")
        self.assertEqual(self.berita.penulis, self.penulis)

    def test_penulis_bisa_hapus_dengan_post(self):
        self.client.force_login(self.penulis)
        self.assertContains(self.client.get(self.detail_url), self.delete_url)
        self.assertEqual(self.client.get(self.delete_url).status_code, 200)
        self.assertTrue(Berita.objects.filter(pk=self.berita.pk).exists())
        response = self.client.post(self.delete_url, follow=True)
        self.assertRedirects(response, self.list_url)
        self.assertContains(response, "Berita berhasil dihapus.")
        self.assertFalse(Berita.objects.filter(pk=self.berita.pk).exists())

    def test_bukan_penulis_ditolak(self):
        self.client.force_login(self.lain)
        response = self.client.get(self.detail_url)
        self.assertNotContains(response, self.update_url)
        self.assertNotContains(response, self.delete_url)
        for url in (self.update_url, self.delete_url):
            self.assertEqual(self.client.get(url).status_code, 403)
            self.assertEqual(self.client.post(url, self.data).status_code, 403)
        self.berita.refresh_from_db()
        self.assertEqual(self.berita.judul, "Berita Awal")

    def test_staff_bisa_ubah_dan_hapus(self):
        self.client.force_login(self.staff)
        self.assertEqual(self.client.get(self.update_url).status_code, 200)
        self.assertRedirects(self.client.post(self.update_url, self.data), self.list_url)
        self.berita.refresh_from_db()
        self.assertEqual(self.berita.judul, "Berita Baru")
        self.assertEqual(self.berita.penulis, self.penulis)
        self.assertEqual(self.client.get(self.delete_url).status_code, 200)
        self.assertRedirects(self.client.post(self.delete_url), self.list_url)
        self.assertFalse(Berita.objects.filter(pk=self.berita.pk).exists())

    def test_csrf_wajib_untuk_hapus(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.penulis)
        self.assertEqual(client.post(self.delete_url).status_code, 403)
        self.assertTrue(Berita.objects.filter(pk=self.berita.pk).exists())

    def test_pencarian_dan_filter_tetap_berfungsi(self):
        self.assertContains(self.client.get(self.list_url, {"q": "Awal"}), "Berita Awal")
        self.assertNotContains(self.client.get(self.list_url, {"q": "Tidak Ada"}), "Berita Awal")
        self.assertContains(self.client.get(self.list_url, {"kategori": self.kategori.pk}), "Berita Awal")
