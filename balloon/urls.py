from django.urls import path
from .views import home, BalloonDetailView, toggle_favorite, favorites_list, register, toggle_favorite_favorites, add_review, profile_view, delete_review

app_name = 'balloon'

urlpatterns = [
    path('', home, name='catalog'),
    path('balloon/<int:pk>/', BalloonDetailView.as_view(), name='balloon_detail'),
    
    path('favorites/', favorites_list, name='favorites_list'),
    path('favorites/toggle/<int:pk>/', toggle_favorite, name='toggle_favorite'),
    path('favorites/remove/<int:pk>/', toggle_favorite_favorites, name='toggle_favorite_favorites'),
    path('register/', register, name='register'),
    path('balloon/<int:pk>/review/', add_review, name='add_review'),
    path('profile/', profile_view, name='profile'),
    path('review/<int:pk>/delete/', delete_review, name='delete_review'),

]
