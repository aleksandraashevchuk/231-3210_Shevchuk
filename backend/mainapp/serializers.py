from rest_framework import serializers  # библиотека сериализаторов DRF
from .models import Developer

class DeveloperSerializer(serializers.ModelSerializer): #авто сериализатор подглядывает в модель и строит поля сам
    class Meta: #с какой моделью работать какие поля включать
        model = Developer
        fields = '__all__'
