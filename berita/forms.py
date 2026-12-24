from django import forms
from .models import Berita

class BeritaForm(forms.ModelForm):
    class Meta:
        model = Berita
        fields = ["judul", "kategori", "isi"]
        widgets = {
            "judul": forms.TextInput(attrs={"class": "form-control"}),
            "kategori": forms.Select(attrs={"class": "form-select"}),
            "isi": forms.Textarea(attrs={"class": "form-control"}),
        }
