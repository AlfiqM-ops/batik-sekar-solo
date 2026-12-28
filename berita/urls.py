from django.urls import path
from . import views

app_name = "berita"

urlpatterns = [
    path("", views.BeritaList.as_view(), name="list"),
    path("<int:pk>/", views.BeritaDetail.as_view(), name="detail"),
    path("tambah/", views.BeritaCreate.as_view(), name="create"),
    path("<int:pk>/ubah/", views.BeritaUpdate.as_view(), name="update"),
    path("<int:pk>/hapus/", views.BeritaDelete.as_view(), name="delete"),
]
