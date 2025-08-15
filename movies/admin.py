from django.contrib import admin
from movies.models import Movie


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'genre', 'release_date', 'resume')
    # list_display = ('id', 'title', 'genre', 'release_date', 'actors', 'resume')

    # search_fields = ('title',)
    # list_filter = ('release_date', 'rating')
    # ordering = ('-release_date',)
    # list_per_page = 10
