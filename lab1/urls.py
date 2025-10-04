
from django.contrib import admin  # подключаем админ-сайт, встроенный в Django
from django.urls import path, include  # path — + один маршрут; include — вклеить набор маршрутов
from rest_framework import routers   # импор роутеров DRF, генерирующих CRUD-пути
from mainapp.views import DeveloperViewSet # импорт CRUD обработчика для Developer

router = routers.DefaultRouter()  # создаем экземпляр роутера. Он знает, как строить URL'ы к ViewSet
router.register(r'developers', DeveloperViewSet)# регистрируем ViewSet под префиксом developers

urlpatterns = [
    path('admin/', admin.site.urls), # по адресу /admin/ подключаем готовые урл админ-панели
    path('', include(router.urls)),  # включаем в корень сайта все урл которые сгенерировал роутер
]
