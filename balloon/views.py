from django.shortcuts import render, get_object_or_404
from django.views.generic import DetailView
from .models import Balloon

def home(request):
    balloons = Balloon.objects.all()

    search_query = request.GET.get('search', '').strip()
    if search_query:
        balloons = balloons.filter(title__icontains=search_query)

    sort_option = request.GET.get('sort', '')
    if sort_option == 'price_asc':
        balloons = balloons.order_by('price')
    elif sort_option == 'price_desc':
        balloons = balloons.order_by('-price')
    elif sort_option == 'title_asc':
        balloons = balloons.order_by('title')
    elif sort_option == 'title_desc':
        balloons = balloons.order_by('-title')

    return render(request, 'balloon/home.html', {
        'balloons': balloons,
        'search_query': search_query,
        'sort_option': sort_option,
    })

class BalloonDetailView(DetailView):
    model = Balloon
    template_name = 'balloon/detail.html'
    context_object_name = 'balloon'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        balloon = self.object
        context['images'] = balloon.images.all()
        return context
