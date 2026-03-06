from django.http import StreamingHttpResponse, Http404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Movie, Episode, TVShow
from .serializers import MovieSerializer
from django.shortcuts import render, get_object_or_404

import os
from wsgiref.util import FileWrapper

# ✅ API to list movies
@api_view(['GET'])
def movie_list(request):
    movies = Movie.objects.all()
    serializer = MovieSerializer(movies, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def tvshow_list(request):
    shows = TVShow.objects.all().values("id", "name")
    return Response(list(shows))

@api_view(['GET'])
def episode_list(request, show_id):
    episodes = Episode.objects.filter(show_id=show_id)\
        .order_by("season", "episode_number")\
        .values("id", "title", "season", "episode_number")

    return Response(list(episodes))




def stream_movie(request, movie_id):

    file_path = None

    # Try movie
    try:
        movie = Movie.objects.get(id=movie_id)
        file_path = movie.file_path
    except Movie.DoesNotExist:
        pass

    # Try episode
    if not file_path:
        try:
            episode = Episode.objects.get(id=movie_id)
            file_path = episode.file_path
        except Episode.DoesNotExist:
            raise Http404("Video not found")

    file_size = os.path.getsize(file_path)
    range_header = request.headers.get("Range", None)

    if range_header:
        byte1, byte2 = 0, None
        match = range_header.replace("bytes=", "").split("-")

        byte1 = int(match[0])
        if match[1]:
            byte2 = int(match[1])

        length = file_size - byte1
        if byte2:
            length = byte2 - byte1 + 1

        file = open(file_path, "rb")
        file.seek(byte1)

        response = StreamingHttpResponse(
            FileWrapper(file),
            status=206,
            content_type="video/mp4",
        )

        response["Content-Length"] = str(length)
        response["Content-Range"] = f"bytes {byte1}-{byte1+length-1}/{file_size}"
        response["Accept-Ranges"] = "bytes"

        return response

    # normal request
    response = StreamingHttpResponse(
        FileWrapper(open(file_path, "rb")),
        content_type="video/mp4",
    )

    response["Content-Length"] = str(file_size)
    response["Accept-Ranges"] = "bytes"

    return response

def home(request):
    return render(request, "movies/index.html")

def movie_player(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    return render(request, "movies/player.html", {"movie": movie})

def show_page(request, show_id):
    show = TVShow.objects.get(id=show_id)
    return render(request, "movies/show.html", {"show": show})