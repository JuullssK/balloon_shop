from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Balloon, Image, Favorite, CartItem, Order, OrderItem

# Register your models here.

admin.site.register(Category)
admin.site.register(Image)
admin.site.register(Favorite)
admin.site.register(CartItem)

@admin.register(Balloon)
class BalloonAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'preview')

    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="60" style="border-radius:6px;" />', obj.image.url)
        return "Нет фото"

    preview.short_description = "Фото"
    
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('balloon', 'quantity', 'price')
    
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'total_price', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'phone', 'email')

    inlines = [OrderItemInline]

    fieldsets = (
        ("Информация о клиенте", {
            "fields": ("user", "name", "phone", "email")
        }),
        ("Детали заказа", {
            "fields": ("total_price", "status", "comment")
        }),
        ("Системная информация", {
            "fields": ("created_at",),
            "classes": ("collapse",)  # сворачиваем блок
        }),
    )

    readonly_fields = ('created_at',)