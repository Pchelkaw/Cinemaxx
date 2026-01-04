from django.urls import path

from movies.views import homepage, movies, specific_genre, movie, contact
app_name = 'movies'

urlpatterns = [
    path('', homepage, name='homepage'),
    path('movies/', movies, name='movies'),
    path('movies/specific-genre/<int:genre_id>/', specific_genre, name='specific_genre'),
    path('movies/index/<int:movie_id>/', movie, name='movie'),
    path('movies/contact/', contact, name='contact'),
]