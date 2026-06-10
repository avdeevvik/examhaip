from django import forms
from .models import Item

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        # Перечисляем поля, которые пользователь заполняет руками
        fields = ['name', 'category', 'price', 'sku'] 
        # Если Мероприятия: fields = ['title', 'location', 'event_date', 'max_guests']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Автоматически натягиваем класс Bootstrap 'form-control' на все поля формы
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'