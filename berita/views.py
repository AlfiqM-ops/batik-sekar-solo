from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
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
    """Berita hanya dapat diubah atau dihapus oleh penulis atau staff."""

    def test_func(self):
        return self.request.user.is_staff or self.get_object().penulis == self.request.user


class BeritaCreate(SuccessMessageMixin, LoginRequiredMixin, CreateView):
    model = Berita
    form_class = BeritaForm
    success_url = reverse_lazy("berita:list")
    success_message = "Berita berhasil ditambahkan."

    def form_valid(self, form):
        form.instance.penulis = self.request.user
        return super().form_valid(form)


class BeritaUpdate(SuccessMessageMixin, PemilikMixin, UpdateView):
    model = Berita
    form_class = BeritaForm
    success_url = reverse_lazy("berita:list")
    success_message = "Berita berhasil diperbarui."


class BeritaDelete(SuccessMessageMixin, PemilikMixin, DeleteView):
    model = Berita
    success_url = reverse_lazy("berita:list")
    success_message = "Berita berhasil dihapus."
