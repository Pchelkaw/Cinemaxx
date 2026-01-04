from django.db import models


class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Genre"
        verbose_name_plural = "Genres"


class Movie(models.Model):
    title = models.CharField(max_length=200)
    genre = models.ForeignKey(Genre, on_delete=models.SET_NULL, null=True, blank=True, related_name='movies')
    release_date = models.DateField()
    duration = models.PositiveIntegerField(help_text="Duration in minutes")
    directors = models.CharField(max_length=255, blank=True)
    cast = models.TextField(blank=True)
    description = models.TextField()
    poster = models.ImageField(upload_to='movie_posters/', null=True, blank=True)
    trailer = models.FileField(upload_to='movie_trailers/', null=True, blank=True)
    rating = models.FloatField(default=0, help_text="Rating out of 10")
    is_active = models.BooleanField(default=True)
    age_rating = models.CharField(max_length=10, default="16+") 
    is_trending = models.BooleanField(default=False) 
    is_coming_soon = models.BooleanField(default=False) 
    is_hero = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-release_date']
