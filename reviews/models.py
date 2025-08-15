from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator


class Review(models.Model):
    movie = models.ForeignKey('movies.Movie', on_delete=models.PROTECT, related_name='reviews')
    stars = models.IntegerField(validators=[
        MinValueValidator(0, message='Minimum value is 0'),
        MaxValueValidator(5, message='Maximum value is 5')
    ])
    comment = models.TextField(null=True, blank=True)
    # user = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='reviews')
    # rating = models.IntegerField()
    # created_at = models.DateTimeField(auto_now_add=True)
    # updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        # return f'Review by {self.user.username} for {self.movie.title}'
        return self.movie
