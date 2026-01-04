from django.shortcuts import render, get_object_or_404
from .models import Movie, Genre
from tickets.models import Showtime

def homepage(request):
    genres = Genre.objects.all()
    return render(request, 'movies/homepage.html', {'genres': genres})

def movies(request):
    trending_movies = Movie.objects.filter(is_trending=True)
    coming_soon_movies = Movie.objects.filter(is_coming_soon=True)
    hero_movies = Movie.objects.filter(is_hero=True)[:4]
    all_movies = Movie.objects.all()
    
    context = {
        'trending': trending_movies,
        'coming_soon_movies': coming_soon_movies,
        'hero_movies': hero_movies,
        'all_movies': all_movies
    }
    return render(request, 'movies/movies.html', context)

def specific_genre(request, genre_id): 
    genre = get_object_or_404(Genre, id=genre_id)
    movies = Movie.objects.filter(genre=genre) 
    return render(request, 'movies/specific_genre.html', {'genre': genre, 'movies': movies})

def movie(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    showtimes = Showtime.objects.filter(movie=movie).order_by('start_time')
    return render(request, 'movies/index.html', {'movie': movie, 'showtimes': showtimes})

def contact(request):
    return render(request, 'movies/contact.html')