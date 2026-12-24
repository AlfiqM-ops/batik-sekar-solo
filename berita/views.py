from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import (ListView, DetailView, CreateView,
                                  UpdateView, DeleteView)
from .forms import BeritaForm
from .models import Berita, Kategori

class BeritaList(ListView):
    model = Berita
    paginate_by = 6

    def get_queryset(self):
        data = super().get_queryset()
        q = self.request.GET.get("q", "")
        kategori = self.request.GET.get("kategori", "")
        if q:
            data = data.filter(judul__icontains=q)
        if kategori.isdigit():
            data = data.filter(kategori_id=kategori)
        return data

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["daftar_kategori"] = Kategori.objects.all()
        return context

class BeritaDetail(DetailView):
    model = Berita

class PemilikMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        berita = self.get_object()
        user = self.request.user
        return user.is_staff or berita.penulis == user

class BeritaCreate(SuccessMessageMixin, LoginRequiredMixin, CreateView):
    success_message = "Berita berhasil ditambahkan."
    model = Berita
    form_class = BeritaForm
    success_url = reverse_lazy("berita:list")

    def form_valid(self, form):
        form.instance.penulis = self.request.user
        return super().form_valid(form)

class BeritaUpdate(SuccessMessageMixin, PemilikMixin, UpdateView):
    success_message = "Berita berhasil diperbarui."
    model = Berita
    form_class = BeritaForm
    success_url = reverse_lazy("berita:list")

class BeritaDelete(SuccessMessageMixin, PemilikMixin, DeleteView):
    success_message = "Berita berhasil dihapus."
    model = Berita
    success_url = reverse_lazy("berita:list")