from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
# Импортируем модель Movie из соседнего приложения movies
from movies.models import Movie
# Импортируем модель User (лучшая практика через settings)
from django.conf import settings

class Review(models.Model):
    movie = models.ForeignKey(
        Movie, 
        on_delete=models.CASCADE, 
        related_name='reviews',
        verbose_name="Фильм"
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        verbose_name="Пользователь"
    )
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        verbose_name="Рейтинг"
    )
    text = models.TextField(verbose_name="Текст отзыва")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Уникальность: один пользователь — один отзыв на фильм
        unique_together = ('movie', 'user') 
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"

    def __str__(self):
        return f"{self.user} - {self.movie} ({self.rating})"