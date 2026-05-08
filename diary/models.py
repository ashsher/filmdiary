from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Movie(models.Model):
    tmdb_id = models.IntegerField(unique=True)
    title = models.CharField(max_length=200)
    overview = models.TextField(blank=True)
    release_year = models.IntegerField(null=True, blank=True)
    poster_url = models.URLField(blank=True)
    genre = models.CharField(max_length=50)
    media_type = models.CharField(max_length=20, default='movie')  # 'movie' or 'tv'
    
    def __str__(self):
        return f"{self.title} ({self.release_year})"
    
class DiaryEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='entries')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='entries')
    rating = models.IntegerField(null=True, blank=True)
    review = models.CharField(max_length=300, blank=True)
    watched_on = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.movie.title}"