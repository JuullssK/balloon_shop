from django.shortcuts import render, get_object_or_404
from .models import Balloon

def home(request):
    balloons = Balloon.objects.all()
    return render(request, 'balloon/home.html', {'balloons': balloons})

def balloon_detail(request, pk):
    balloon = get_object_or_404(Balloon, pk=pk)
    images = balloon.images.all()
    return render(request, 'balloon/detail.html', {'balloon': balloon, 'images': images})
