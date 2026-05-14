from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название категории")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ['name']

    def __str__(self):
        return self.name
    
class Balloon(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")

    title = models.CharField(max_length=255, verbose_name="Название")
    description = models.TextField(verbose_name="Описание", blank=True)

    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")

    color = models.CharField(max_length=100, verbose_name="Цвет")
    size = models.CharField(max_length=100, verbose_name="Размер")

    image = models.ImageField(upload_to='balloons/', blank=True, null=True)

    class Meta:
        verbose_name = "Шар"
        verbose_name_plural = "Шары"
        ordering = ['title']

    def __str__(self):
        return self.title

class Image(models.Model):
    balloon = models.ForeignKey(Balloon, on_delete=models.CASCADE, verbose_name="Товар", related_name="images")
    path = models.CharField(max_length=255, verbose_name="Путь к изображению")

    class Meta:
        verbose_name = "Изображение"
        verbose_name_plural = "Изображения"

    def __str__(self):
        return f"Фото для {self.balloon.title}"

class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    balloon = models.ForeignKey(Balloon, on_delete=models.CASCADE, verbose_name="Товар")

    class Meta:
        verbose_name = "Избранное"
        verbose_name_plural = "Избранные товары"
        unique_together = ('user', 'balloon')

    def __str__(self):
        return f"{self.user.username} → {self.balloon.title}"

class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    balloon = models.ForeignKey(Balloon, on_delete=models.CASCADE, verbose_name="Товар")
    quantity = models.IntegerField(default=1, verbose_name="Количество")

    class Meta:
        verbose_name = "Элемент корзины"
        verbose_name_plural = "Корзина"

    def __str__(self):
        return f"{self.balloon.title} x {self.quantity}"

class Order(models.Model):

    STATUS_PENDING = 'pending'
    STATUS_PROCESSING = 'processing'
    STATUS_COMPLETED = 'completed'
    STATUS_CANCELLED = 'cancelled'

    STATUS_CHOICES = [
        (STATUS_PENDING, 'Ожидает обработки'),
        (STATUS_PROCESSING, 'В обработке'),
        (STATUS_COMPLETED, 'Выполнен'),
        (STATUS_CANCELLED, 'Отменён'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Сумма заказа")

    name = models.CharField(max_length=255, verbose_name="Имя", blank=False)
    phone = models.CharField(max_length=50, verbose_name="Телефон", blank=False)
    email = models.EmailField(verbose_name="Email", blank=False)
    comment = models.TextField(blank=True, verbose_name="Комментарий")
    

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
        verbose_name="Статус"
    )

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"
        ordering = ['-id']

    def __str__(self):
        return f"Заказ #{self.id}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name="Заказ")
    balloon = models.ForeignKey(Balloon, on_delete=models.CASCADE, verbose_name="Товар")

    quantity = models.IntegerField(verbose_name="Количество")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")

    class Meta:
        verbose_name = "Товар в заказе"
        verbose_name_plural = "Товары в заказе"

    def __str__(self):
        return f"{self.balloon.title} x {self.quantity}"

class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    balloon = models.ForeignKey(Balloon, on_delete=models.CASCADE, related_name='reviews')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Отзыв от {self.user.username}"
