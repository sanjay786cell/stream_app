import os
from django.http import HttpResponse, StreamingHttpResponse
from wsgiref.util import FileWrapper
from .models import Movie

def stream_movie(request, movie_id):
    movie = Movie.objects.get(id=movie_id)
    file_path = movie.file_path
    file_size = os.path.getsize(file_path)

    range_header = request.headers.get('Range', None)

    if range_header:
        byte1, byte2 = 0, None
        match = range_header.replace('bytes=', '').split('-')
        byte1 = int(match[0])
        if match[1]:
            byte2 = int(match[1])

        length = file_size - byte1
        if byte2:
            length = byte2 - byte1 + 1

        file = open(file_path, 'rb')
        file.seek(byte1)

        response = StreamingHttpResponse(
            FileWrapper(file),
            status=206,
            content_type='video/mp4'
        )

        response['Content-Length'] = str(length)
        response['Content-Range'] = f'bytes {byte1}-{byte1+length-1}/{file_size}'
        return response

    return StreamingHttpResponse(
        FileWrapper(open(file_path, 'rb')),
        content_type='video/mp4'
    )