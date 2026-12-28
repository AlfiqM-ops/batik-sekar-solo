from django.views.generic import ListView, DetailView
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