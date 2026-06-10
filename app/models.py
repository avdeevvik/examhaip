from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone # Нужен для проверки дат (например, в мероприятиях)

class Item(models.Model):
    # --- ПОЛЯ ДЛЯ ВАРИАНТА 1 (ТОВАРЫ) ---
    name = models.CharField(max_length=150, verbose_name="Название")
    category = models.CharField(max_length=100, verbose_name="Категория")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    sku = models.CharField(max_length=50, unique=True, verbose_name="Артикул")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    # --- ЕСЛИ В БИЛЕТЕ МЕРОПРИЯТИЯ (ВАРИАНТ 2), ПОЛЯ БУДУТ ТАКИМИ: ---
    # title = models.CharField(max_length=200, verbose_name="Название")
    # location = models.CharField(max_length=150, verbose_name="Место проведения")
    # event_date = models.DateTimeField(verbose_name="Дата проведения")
    # max_guests = models.IntegerField(verbose_name="Макс. гостей")
    # created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        # Отображение объекта в админке. Замени на self.title, если будут Мероприятия
        return self.name

    def clean(self):
        """
        Кастомная валидация. Работает И в админке, И во вьюхах, И в формах.
        """
        super().clean()
        errors = {}

        # 1. Проверка на пустоту строк (Django по умолчанию пропускает пробелы)
        if not self.name or self.name.strip() == '':
            errors['name'] = 'Название не может быть пустым или состоять из пробелов.'

        # 2. Проверка числовых полей (Цена > 0)
        if self.price is not None and self.price <= 0:
            errors['price'] = 'Цена должна быть строго больше нуля.'

        # 3. ШАБЛОН ДЛЯ ДАТЫ (Если выпадут Мероприятия — раскомментируй):
        # if self.event_date and self.event_date < timezone.now():
        #     errors['event_date'] = 'Дата мероприятия не может быть в прошлом!'

        # 4. ШАБЛОН ДЛЯ МАКС. ГОСТЕЙ (Если выпадут Мероприятия — раскомментируй):
        # if self.max_guests is not None and self.max_guests <= 0:
        #     errors['max_guests'] = 'Количество гостей должно быть больше нуля.'

        # Если накопились ошибки, выбрасываем их все разом
        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        # КРИТИЧЕСКИ ВАЖНО: заставляем Django запускать clean() перед каждым сохранением в БД
        self.full_clean()
        super().save(*args, **kwargs)