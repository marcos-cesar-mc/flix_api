from django.db import models


NATIONALITY_CHOICES = (
    ('USA', 'United States'),
    ('BRAZIL', 'Brazil'),
    ('UK', 'United Kingdom'),
    ('CANADA', 'Canada'),
    ('FRANCE', 'France'),
    ('GERMANY', 'Germany'),
    ('ITALY', 'Italy'),
    ('SPAIN', 'Spain'),
    ('JAPAN', 'Japan'),
    ('INDIA', 'India'),
)


class Actor(models.Model):
    name = models.CharField(max_length=200)
    birthday = models.DateField(null=True, blank=True)

    nationality = models.CharField(
        max_length=100,
        choices=NATIONALITY_CHOICES,
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name
