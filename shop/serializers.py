# serializers.py
from rest_framework import serializers

class ProductSerializer(serializers.Serializer):
    name = serializers.CharField()
    price = serializers.IntegerField()
    is_available = serializers.BooleanField()
    image = serializers.URLField()
    rating = serializers.FloatField()
    specifications = serializers.DictField()

class CategorySerializer(serializers.Serializer):
    category = serializers.CharField()
    products = ProductSerializer(many=True)
