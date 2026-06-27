from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.db import OperationalError, ProgrammingError
from django.shortcuts import get_object_or_404, redirect, render
from django.templatetags.static import static
from django.views.decorators.http import require_POST

from .forms import ArtworkForm
from .models import Artwork


ARTWORKS = [
    {
        "title": "Blue House",
        "fa_title": "خانه آبی",
        "year": "2024",
        "medium": "Watercolor on paper",
        "size": "Landscape study",
        "image_url": static("gallery/images/blue-house-enhanced.jpg"),
        "accent": "indigo",
    },
    {
        "title": "Forest Cabin",
        "fa_title": "کلبه میان درخت‌ها",
        "year": "2026",
        "medium": "Watercolor and ink",
        "size": "Original artwork",
        "image_url": static("gallery/images/forest-cabin-enhanced.jpg"),
        "accent": "moss",
    },
    {
        "title": "Star Girl",
        "fa_title": "دختر ستاره‌ها",
        "year": "2025",
        "medium": "Watercolor illustration",
        "size": "Portrait format",
        "image_url": static("gallery/images/stargirl-enhanced.jpg"),
        "accent": "plum",
    },
    
    {
        "title": "Blue Door",
        "fa_title": "در آبی",
        "year": "2025",
        "medium": "Watercolor on paper",
        "size": "Framed piece",
        "image_url": static("gallery/images/blue-door-enhanced.jpg"),
        "accent": "ochre",
    },
    {
        "title": "Quiet Road",
        "fa_title": "مسیر آرام",
        "year": "2026",
        "medium": "Watercolor landscape",
        "size": "Horizontal artwork",
        "image_url": static("gallery/images/quiet-road-enhanced.jpg"),
        "accent": "terracotta",
    },
]


def _database_artworks():
    try:
        artworks = list(Artwork.objects.filter(is_visible=True))
    except (OperationalError, ProgrammingError):
        return []

    accents = ["indigo", "moss", "plum", "ochre", "terracotta"]
    return [
        {
            "title": artwork.title,
            "fa_title": artwork.title,
            "year": artwork.year,
            "medium": artwork.medium,
            "size": artwork.size,
            "image_url": artwork.image.url,
            "accent": "plum" if artwork.featured else accents[index % len(accents)],
        }
        for index, artwork in enumerate(artworks)
        if artwork.image
    ]


def home(request):
    artworks = _database_artworks() or ARTWORKS
    return render(
        request,
        "gallery/home.html",
        {
            "artist_name": "Manisa Studio",
            "hero_image": static("gallery/images/artist-studio-hero.jpg"),
            "studio_image": static("gallery/images/artist-table-enhanced.jpg"),
            "artworks": artworks,
        },
    )


@staff_member_required(login_url="admin:login")
def studio_dashboard(request):
    artworks = Artwork.objects.all()
    return render(
        request,
        "gallery/studio/dashboard.html",
        {
            "artworks": artworks,
            "visible_count": artworks.filter(is_visible=True).count(),
            "hidden_count": artworks.filter(is_visible=False).count(),
            "featured_count": artworks.filter(featured=True).count(),
        },
    )


@staff_member_required(login_url="admin:login")
def studio_artwork_create(request):
    if request.method == "POST":
        form = ArtworkForm(request.POST, request.FILES)
        if form.is_valid():
            artwork = form.save()
            messages.success(request, f"اثر «{artwork.title}» اضافه شد.")
            return redirect("studio_dashboard")
    else:
        form = ArtworkForm(initial={"is_visible": True, "order": Artwork.objects.count() + 1})

    return render(
        request,
        "gallery/studio/artwork_form.html",
        {
            "form": form,
            "page_title": "افزودن اثر جدید",
            "submit_label": "ذخیره اثر",
        },
    )


@staff_member_required(login_url="admin:login")
def studio_artwork_edit(request, pk):
    artwork = get_object_or_404(Artwork, pk=pk)
    if request.method == "POST":
        form = ArtworkForm(request.POST, request.FILES, instance=artwork)
        if form.is_valid():
            artwork = form.save()
            messages.success(request, f"تغییرات «{artwork.title}» ذخیره شد.")
            return redirect("studio_dashboard")
    else:
        form = ArtworkForm(instance=artwork)

    return render(
        request,
        "gallery/studio/artwork_form.html",
        {
            "form": form,
            "artwork": artwork,
            "page_title": "ویرایش اثر",
            "submit_label": "ذخیره تغییرات",
        },
    )


@staff_member_required(login_url="admin:login")
@require_POST
def studio_artwork_toggle(request, pk):
    artwork = get_object_or_404(Artwork, pk=pk)
    artwork.is_visible = not artwork.is_visible
    artwork.save(update_fields=["is_visible"])
    state = "نمایش داده می‌شود" if artwork.is_visible else "مخفی شد"
    messages.success(request, f"اثر «{artwork.title}» {state}.")
    return redirect("studio_dashboard")


@staff_member_required(login_url="admin:login")
@require_POST
def studio_artwork_delete(request, pk):
    artwork = get_object_or_404(Artwork, pk=pk)
    title = artwork.title
    artwork.delete()
    messages.success(request, f"اثر «{title}» حذف شد.")
    return redirect("studio_dashboard")
