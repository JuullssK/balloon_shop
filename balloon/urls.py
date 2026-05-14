from django.urls import path
from .views import home, BalloonDetailView, toggle_favorite, favorites_list, register, toggle_favorite_favorites, add_review, profile_view, delete_review, cart, cart_add, cart_decrease, cart_increase, cart_delete, make_order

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
    path('cart/', cart, name='cart'),
    path('cart/add/<int:pk>/', cart_add, name='cart_add'),
    path('cart/increase/<int:pk>/', cart_increase, name='cart_increase'),
    path('cart/decrease/<int:pk>/', cart_decrease, name='cart_decrease'),
    path('cart/delete/<int:pk>/', cart_delete, name='cart_delete'),
    path('cart/order/', make_order, name='make_order'),

]
