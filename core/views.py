from django.views.generic import TemplateView
from berita.models import Berita


class HomeView(TemplateView):
    template_name = "core/landing.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["berita_terbaru"] = Berita.objects.all()[:3]
        return context