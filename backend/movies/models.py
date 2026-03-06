from django.db import models

# Create your models here.
class Movie(models.Model):
    title = models.CharField(max_length=255)
    file_path = models.TextField()
    #created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class TVShow(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
class Episode(models.Model):
    show = models.ForeignKey(TVShow, on_delete=models.CASCADE)
    season = models.IntegerField()
    episode_number = models.IntegerField()
    title = models.CharField(max_length=255)
    file_path = models.TextField()

    def __str__(self):
        return f"{self.show.name} S{self.season:02}E{self.episode_number:02}"