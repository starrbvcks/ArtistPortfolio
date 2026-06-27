from django.urls import path

from . import views


urlpatterns = [
    path("studio/", views.studio_dashboard, name="studio_dashboard"),
    path("studio/artworks/new/", views.studio_artwork_create, name="studio_artwork_create"),
    path("studio/artworks/<int:pk>/edit/", views.studio_artwork_edit, name="studio_artwork_edit"),
    path("studio/artworks/<int:pk>/toggle/", views.studio_artwork_toggle, name="studio_artwork_toggle"),
    path("studio/artworks/<int:pk>/delete/", views.studio_artwork_delete, name="studio_artwork_delete"),
    path("", views.home, name="home"),
]
