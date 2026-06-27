# Generated manually for the initial portfolio schema.

from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Artwork",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=120, verbose_name="عنوان")),
                ("slug", models.SlugField(max_length=140, unique=True, verbose_name="شناسه")),
                ("image", models.FileField(upload_to="artworks/", verbose_name="تصویر اثر")),
                ("year", models.CharField(blank=True, max_length=20, verbose_name="سال")),
                ("medium", models.CharField(blank=True, max_length=120, verbose_name="تکنیک")),
                ("size", models.CharField(blank=True, max_length=80, verbose_name="اندازه")),
                ("description", models.TextField(blank=True, verbose_name="توضیح")),
                ("featured", models.BooleanField(default=False, verbose_name="اثر شاخص")),
                ("is_visible", models.BooleanField(default=True, verbose_name="نمایش داده شود")),
                ("order", models.PositiveIntegerField(default=0, verbose_name="ترتیب")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ثبت")),
            ],
            options={
                "verbose_name": "اثر",
                "verbose_name_plural": "آثار",
                "ordering": ["order", "-created_at"],
            },
        ),
    ]
