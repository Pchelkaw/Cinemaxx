from django.contrib import admin
from .models import Movie, Genre


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'genre', 'release_date', 'duration', 'rating', 'age_rating', 'is_trending', 'is_coming_soon', 'is_hero', 'is_active')
    list_filter = ('genre', 'release_date', 'is_active', 'is_trending', 'is_coming_soon', 'is_hero')
    search_fields = ('title', 'description', 'directors', 'cast')
    list_editable = ('is_active', 'is_trending', 'is_coming_soon', 'is_hero')
    fieldsets = (
        ('Movie Info', {
            'fields': ('title', 'description', 'genre', 'duration', 'rating', 'age_rating')
        }),
        ('Cast & Crew', {
            'fields': ('directors', 'cast')
        }),
        ('Media', {
            'fields': ('poster', 'trailer')
        }),
        ('Availability', {
            'fields': ('is_active', 'release_date', 'is_trending', 'is_coming_soon', 'is_hero')
        }),
    )
