from django.urls import path
from .views import movie_list, stream_movie, home, movie_player, tvshow_list, episode_list, show_page

urlpatterns = [
    path('', home),
    path("movies/", movie_list),
    path('tvshows/', tvshow_list),                 # ⭐ NEW
    path('episodes/<int:show_id>/', episode_list),
    path('movie/<int:movie_id>/', movie_player),
    path("stream/<int:movie_id>/", stream_movie),
    path('show/<int:show_id>/', show_page),
]