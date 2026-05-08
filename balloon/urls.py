from django.urls import path
from .views import home, BalloonDetailView, toggle_favorite, favorites_list, register

app_name = 'balloon'

urlpatterns = [
    path('', home, name='catalog'),
    path('balloon/<int:pk>/', BalloonDetailView.as_view(), name='balloon_detail'),
    
    path('favorites/', favorites_list, name='favorites_list'),
    path('favorites/toggle/<int:pk>/', toggle_favorite, name='toggle_favorite'),
    path('register/', register, name='register'),
]
