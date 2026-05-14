from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import DetailView
from .models import Balloon
from .models import Favorite
from .models import Category
from .models import Review
from .models import CartItem
from .models import OrderItem
from .models import Order
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import OrderForm


def home(request):
    balloons = Balloon.objects.all()

    search_query = request.GET.get('search', '').strip()
    if search_query:
        balloons = balloons.filter(title__icontains=search_query)
        
    category_id = request.GET.get('category')
    if category_id:
        balloons = balloons.filter(category_id=category_id)

    categories = Category.objects.all()

    sort_option = request.GET.get('sort', '')
    if sort_option == 'price_asc':
        balloons = balloons.order_by('price')
    elif sort_option == 'price_desc':
        balloons = balloons.order_by('-price')
    elif sort_option == 'title_asc':
        balloons = balloons.order_by('title')
    elif sort_option == 'title_desc':
        balloons = balloons.order_by('-title')
        
    favorite_ids = []
    if request.user.is_authenticated:
        favorite_ids = Favorite.objects.filter(user=request.user).values_list('balloon_id', flat=True)

    return render(request, 'balloon/home.html', {
        'balloons': balloons,
        'search_query': search_query,
        'sort_option': sort_option,
        'favorite_ids': favorite_ids,
        'categories': categories,
        'selected_category': category_id,
    })

class BalloonDetailView(DetailView):
    model = Balloon
    template_name = 'balloon/detail.html'
    context_object_name = 'balloon'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        balloon = self.object
        context['images'] = balloon.images.all()
       
        if self.request.user.is_authenticated:
            context['is_favorite'] = Favorite.objects.filter(
                user=self.request.user,
                balloon=balloon
            ).exists()
        else:
                context['is_favorite'] = False

        return context

def toggle_favorite(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')

    balloon = get_object_or_404(Balloon, pk=pk)

    fav = Favorite.objects.filter(user=request.user, balloon=balloon)

    if fav.exists():
        fav.delete() 
    else:
        Favorite.objects.create(user=request.user, balloon=balloon) 

    return redirect(request.META.get('HTTP_REFERER', 'balloon:catalog'))

def toggle_favorite_favorites(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')

    balloon = get_object_or_404(Balloon, pk=pk)

    fav = Favorite.objects.filter(user=request.user, balloon=balloon)
    if fav.exists():
        fav.delete()

    return redirect('balloon:favorites_list')


def favorites_list(request):
    if not request.user.is_authenticated:
        return redirect('login')

    favorites = Favorite.objects.filter(user=request.user).select_related('balloon')

    return render(request, 'balloon/favorites.html', {
        'favorites': favorites
    })

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'balloon/register.html', {'form': form})

def add_review(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')

    balloon = get_object_or_404(Balloon, pk=pk)

    if request.method == 'POST':
        text = request.POST.get('text')
        if text.strip():
            Review.objects.create(
                user=request.user,
                balloon=balloon,
                text=text
            )

    return redirect('balloon:balloon_detail', pk=pk)

def delete_review(request, review_id):
    review = get_object_or_404(Review, id=review_id)

    if request.user == review.user:
        review.delete()

    return redirect('balloon:balloon_detail', pk=review.balloon.id)

@login_required
def profile_view(request):
    my_reviews = Review.objects.filter(user=request.user).order_by('-created_at')
    my_orders = Order.objects.filter(user=request.user).order_by('-id')
    
    return render(request, 'balloon/profile.html', {
        'my_reviews': my_reviews,
        'my_orders': my_orders,
        })

@login_required
def delete_review(request, pk):
    review = get_object_or_404(Review, pk=pk)

    if review.user != request.user:
        messages.error(request, "Вы не можете удалить чужой комментарий.")
        return redirect('balloon:balloon_detail', pk=review.balloon.id)

    review.delete()
    messages.success(request, "Комментарий удалён.")
    return redirect('balloon:balloon_detail', pk=review.balloon.id)

def cart_add(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')

    balloon = get_object_or_404(Balloon, pk=pk)
    item, created = CartItem.objects.get_or_create(
        user=request.user,
        balloon=balloon
    )

    if not created:
        item.quantity += 1
        item.save()

    return redirect(request.META.get('HTTP_REFERER', 'balloon:catalog'))

def cart_increase(request, pk):
    item = get_object_or_404(CartItem, user=request.user, balloon_id=pk)
    item.quantity += 1
    item.save()
    return redirect('balloon:cart')

def cart_decrease(request, pk):
    item = get_object_or_404(CartItem, user=request.user, balloon_id=pk)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect('balloon:cart')

def cart(request):
    items = CartItem.objects.filter(user=request.user)
    favorite_ids = Favorite.objects.filter(user=request.user).values_list('balloon_id', flat=True)

    total_price = sum(item.balloon.price * item.quantity for item in items)
    total_quantity = sum(item.quantity for item in items)

    form = OrderForm()

    return render(request, 'balloon/cart.html', {
        'items': items,
        'favorite_ids': favorite_ids,
        'total_price': total_price,
        'total_quantity': total_quantity,
        'form': form,
    })

def cart_delete(request, pk):
    item = get_object_or_404(CartItem, user=request.user, balloon_id=pk)
    item.delete()
    return redirect('balloon:cart')

@login_required
def make_order(request):
    items = CartItem.objects.filter(user=request.user)
    favorite_ids = Favorite.objects.filter(user=request.user).values_list('balloon_id', flat=True)
    total_price = sum(i.balloon.price * i.quantity for i in items)
    total_quantity = sum(i.quantity for i in items)

    if request.method == "POST":
        form = OrderForm(request.POST)

        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.total_price = total_price
            order.save()

            for item in items:
                OrderItem.objects.create(
                    order=order,
                    balloon=item.balloon,
                    quantity=item.quantity,
                    price=item.balloon.price
                )

            items.delete()

            messages.success(request, "Заказ успешно оформлен!")
            return redirect('balloon:catalog')

        return render(request, "balloon/cart.html", {
            "items": items,
            "favorite_ids": favorite_ids,
            "total_price": total_price,
            "total_quantity": total_quantity,
            "form": form,
        })

    form = OrderForm()
    return render(request, "balloon/cart.html", {
        "items": items,
        "favorite_ids": favorite_ids,
        "total_price": total_price,
        "total_quantity": total_quantity,
        "form": form,
    })