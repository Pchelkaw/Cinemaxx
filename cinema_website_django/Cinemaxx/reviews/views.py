from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from movies.models import Movie
from .forms import ReviewForm

@login_required
def add_review(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.movie = movie
            review.user = request.user
            review.save()
    return redirect('movies', pk=movie_id) # Замените 'movie_detail' на имя вашего url для страницы фильма