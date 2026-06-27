from django.db import models


class Artwork(models.Model):
    title = models.CharField("عنوان", max_length=120)
    slug = models.SlugField("شناسه", max_length=140, unique=True)
    image = models.FileField("تصویر اثر", upload_to="artworks/")
    year = models.CharField("سال", max_length=20, blank=True)
    medium = models.CharField("تکنیک", max_length=120, blank=True)
    size = models.CharField("اندازه", max_length=80, blank=True)
    description = models.TextField("توضیح", blank=True)
    featured = models.BooleanField("اثر شاخص", default=False)
    is_visible = models.BooleanField("نمایش داده شود", default=True)
    order = models.PositiveIntegerField("ترتیب", default=0)
    created_at = models.DateTimeField("تاریخ ثبت", auto_now_add=True)

    class Meta:
        ordering = ["order", "-created_at"]
        verbose_name = "اثر"
        verbose_name_plural = "آثار"

    def __str__(self):
        return self.title
