from django.urls import path
from .views import home, BalloonDetailView

app_name = 'balloon'

urlpatterns = [
    path('', home, name='catalog'),
    path('balloon/<int:pk>/', BalloonDetailView.as_view(), name='balloon_detail'),
]
