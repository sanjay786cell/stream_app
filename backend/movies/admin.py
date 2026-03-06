from django.contrib import admin
from .models import Movie, TVShow, Episode
# Register your models here.
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ("title", "file_path")


@admin.register(TVShow)
class TVShowAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Episode)
class EpisodeAdmin(admin.ModelAdmin):
    list_display = ("show", "season", "episode_number", "title")
    list_filter = ("show", "season")