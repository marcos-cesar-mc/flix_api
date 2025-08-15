from rest_framework import serializers
from genres.models import Genre


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = '__all__'  # Ou liste os campos específicos, como ['id', 'name']
        # fields = ['name']
