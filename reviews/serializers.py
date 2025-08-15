from rest_framework import serializers
from reviews.models import Review


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'
        # fields = ['id', 'movie', 'stars', 'comment']
        # read_only_fields = ['id']
        # extra_kwargs = {
        #     'movie': {'required': True},
        #     'stars': {'required': True, 'min_value': 0, 'max_value': 5},
        #     'comment': {'required': False}
        # }
