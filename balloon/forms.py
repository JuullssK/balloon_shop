from django import forms
from .models import Order
import re

class OrderForm(forms.ModelForm):

    class Meta:
        model = Order
        fields = ['name', 'phone', 'email', 'comment']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Ваше имя',
                'class': 'order-input'
            }),
            'phone': forms.TextInput(attrs={
                'placeholder': '+375 (__) ___-__-__',
                'class': 'order-input'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'example@mail.com',
                'class': 'order-input'
            }),
            'comment': forms.Textarea(attrs={
                'placeholder': 'Комментарий к заказу (необязательно)',
                'rows': 3,
                'class': 'order-input'
            }),
        }
        
        error_messages = {
            'name': {
                'required': 'Пожалуйста, введите имя.',
            },
            'phone': {
                'required': 'Пожалуйста, введите номер телефона.',
            },
            'email': {
                'required': 'Пожалуйста, введите email.',
                'invalid': 'Введите корректный email.',
            },
        }

    def clean_name(self):
        name = self.cleaned_data['name']
        if len(name) < 2:
            raise forms.ValidationError("Имя должно содержать минимум 2 символа.")
        return name

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        pattern = r'^\+375\s?\(?\d{2}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}$'
        if not re.match(pattern, phone):
            raise forms.ValidationError("Введите номер в формате +375 (XX) XXX-XX-XX.")
        return phone


    def clean_email(self):
        email = self.cleaned_data['email']
        if not email.endswith(('.com', '.ru', '.by', '.de')):
            raise forms.ValidationError("Введите корректный email.")
        return email

