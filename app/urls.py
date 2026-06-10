from django.urls import path
from . import views

urlpatterns = [
    path('ping/', views.ping, name='ping'), # Маршрут для теста
    path('', views.item_list, name='index'), # Главная страница (список)
    path('create/', views.item_create, name='create'), # Создание
    path('<int:pk>/update/', views.item_update, name='update'), # Редактирование
    path('<int:pk>/delete/', views.item_delete, name='delete'), # Удаление
]