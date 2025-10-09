from django.shortcuts import render
from rest_framework import viewsets  # базовые обработчики DRF
from .models import Developer
from .serializers import DeveloperSerializer

class DeveloperViewSet(viewsets.ModelViewSet):  # наследуемся от ModelViewSet, в котором уже реализованы все CRUD-методы
    queryset = Developer.objects.all() # ленивый список всех разработчиков
    serializer_class = DeveloperSerializer # Указываем сериализатор для преобразования объектов модели в JSON входящие и выходящие


