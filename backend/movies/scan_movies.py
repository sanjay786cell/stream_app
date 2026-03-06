import os
import re
from .models import Movie, TVShow, Episode

MEDIA_DIR = "/mnt/hdd/Videos"

VIDEO_EXTENSIONS = (".mp4", ".mkv", ".avi")


TV_PATTERN = re.compile(r"(.*?)[ ._-]*S(\d{2})E(\d{2})", re.IGNORECASE)


def clean_title(filename):
    name = os.path.splitext(filename)[0]
    name = name.replace("_", " ").replace(".", " ")
    name = re.sub(r"\s+", " ", name).strip()
    return name


def scan_movies():

    for root, dirs, files in os.walk(MEDIA_DIR):

        for file in files:
            if not file.lower().endswith(VIDEO_EXTENSIONS):
                continue

            full_path = os.path.join(root, file)

            # ⭐ Detect TV show episode
            match = TV_PATTERN.search(file)

            if match:
                show_name = match.group(1).strip()
                season = int(match.group(2))
                episode_no = int(match.group(3))

                show, _ = TVShow.objects.get_or_create(name=show_name)

                Episode.objects.get_or_create(
                    show=show,
                    season=season,
                    episode_number=episode_no,
                    defaults={
                        "title": clean_title(file),
                        "file_path": full_path,
                    },
                )

            else:
                # treat as movie
                Movie.objects.get_or_create(
                    file_path=full_path,
                    defaults={"title": clean_title(file)},
                )