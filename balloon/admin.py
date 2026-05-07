from django.contrib import admin
from .models import Category, Balloon, Image, Favorite, CartItem, Order, OrderItem

# Register your models here.

admin.site.register(Category)
admin.site.register(Balloon)
admin.site.register(Image)
admin.site.register(Favorite)
admin.site.register(CartItem)
admin.site.register(Order)
admin.site.register(OrderItem)