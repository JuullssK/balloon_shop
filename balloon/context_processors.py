from .models import CartItem

def cart_counter(request):
    if request.user.is_authenticated:
        total = sum(item.quantity for item in CartItem.objects.filter(user=request.user))
        return {'cart_total_count': total}
    return {'cart_total_count': 0}
