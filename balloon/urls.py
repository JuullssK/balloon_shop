from django.urls import path
from . import views

app_name = 'balloon'

urlpatterns = [
    path('', views.home, name='catalog'),
    path('balloon/<int:pk>/', views.balloon_detail, name='balloon_detail'),
]
