from django import forms
from django.utils.text import slugify

from .models import Artwork


class ArtworkForm(forms.ModelForm):
    class Meta:
        model = Artwork
        fields = [
            "title",
            "image",
            "year",
            "medium",
            "size",
            "description",
            "featured",
            "is_visible",
            "order",
        ]
        labels = {
            "title": "نام اثر",
            "image": "تصویر نقاشی",
            "year": "سال",
            "medium": "تکنیک",
            "size": "اندازه / فرمت",
            "description": "توضیحات اثر",
            "featured": "اثر شاخص",
            "is_visible": "نمایش در سایت",
            "order": "ترتیب نمایش",
        }
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "مثلا Blue House"}),
            "year": forms.TextInput(attrs={"placeholder": "مثلا 2026"}),
            "medium": forms.TextInput(attrs={"placeholder": "Watercolor on paper"}),
            "size": forms.TextInput(attrs={"placeholder": "Portrait / Landscape / 30x40"}),
            "description": forms.Textarea(attrs={"rows": 5, "placeholder": "توضیح کوتاهی درباره اثر بنویسید..."}),
        }

    def save(self, commit=True):
        artwork = super().save(commit=False)
        if not artwork.slug:
            base_slug = slugify(artwork.title, allow_unicode=True) or "artwork"
            slug = base_slug
            counter = 2
            while Artwork.objects.filter(slug=slug).exclude(pk=artwork.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            artwork.slug = slug
        if commit:
            artwork.save()
            self.save_m2m()
        return artwork
