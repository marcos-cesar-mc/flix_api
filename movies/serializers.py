from django.db.models import Avg
from rest_framework import serializers
from actors.serializers import ActorSerializer
from movies.models import Movie
from genres.models import Genre
from genres.serializers import GenreSerializer
from actors.models import Actor


class MovieModelSerializer(serializers.ModelSerializer):
    # Transferimos a linha abaixo, de cálculo do rate (avaliação) do filme para a classe MovieListDetailSerializer
    # rate = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Movie
        fields = '__all__'

    # Transferimos a linha abaixo, de cálculo do rate (avaliação) do filme para a classe MovieListDetailSerializer
    '''
    def get_rate(self, obj):
        # Implementar a lógica "manual" para calcular a média de avaliações do filme
        # reviews = obj.reviews.all()

        # if reviews.exists():
        #    return sum(review.stars for review in reviews) / reviews.count()

        # Implementar a lógica "mais elegante", usando os recursos do ORM Django, para calcular a média de
        # avaliações do filme
        rate = obj.reviews.aggregate(Avg('stars'))['stars__avg']

        if rate:
            return round(rate, 1)

        return None
    '''
        
    def validate_release_date(self, value):
        if value.year < 1890:
            raise serializers.ValidationError("A data de lançamento do filme deve ser superior à 1890.")

        return value

    def validate_resume(self, value):
        if len(value) > 200:
            raise serializers.ValidationError("O resumo do filme não pode exceder 200 caracteres.")

        return value


class MovieListDetailSerializer(serializers.ModelSerializer):
    actors = ActorSerializer(many=True) # O parâmetro many é necessário porque temos vários atores num filme
    genre = GenreSerializer() # Aqui o parâmetro many não é necessário, porque um filme tem apenas 1 gênero
    rate = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Movie
        # fields = '__all__'
        fields = ['id', 'title', 'genre', 'actors', 'release_date', 'rate', 'resume']

    def get_rate(self, obj):
        # Implementar a lógica "mais elegante", usando os recursos do ORM Django, para calcular a média de
        # avaliações do filme
        rate = obj.reviews.aggregate(Avg('stars'))['stars__avg']

        if rate:
            return round(rate, 1)

        return None
