```bash
# 1. Создаем папку для экзамена
mkdir exam_project

# 2. Заходим в созданную папку
cd exam_project

# 3. Клонируем этот репозиторий (ОБЯЗАТЕЛЬНО С ТОЧКОЙ НА КОНЦЕ!)
git clone https://github.com/avdeevvik/examhaip.git .

# 4. Открываем проект в редакторе VS Code
code .


## 📦 ЧАСТЬ 1. Запуск окружения (Первые 5 минут)

```bash
# 1. Создаем виртуальное окружение
python3 -m venv venv

# 2. Активируем его
source venv/bin/activate

# 3. Устанавливаем библиотеки
pip install django python-dotenv whitenoise

```

### ⚙️ Создание файла конфигурации

В корне проекта (рядом с файлом `manage.py`) создай файл с именем **`.env`** и напиши внутри две строчки:

```env
DEBUG=True
SECRET_KEY=exam-super-secret-key-2026

```

---

## 🛠️ ЧАСТЬ 2. Подгонка под Билет (Код)

Допустим, в билете задание: **«Сделать СУБД для Книг. Поля: Название (title), Автор (author), Год (year), Цена (price). Валидация: цена > 0, год не в будущем»**.
Класс `Item` переименовывать не нужно, меняем только поля внутри него!

### 1. Меняем поля и валидацию ➡️ Открой `app/models.py`

Замени всё содержимое файла на код под твой билет:

```python
from django.db import models
from django.core.exceptions import ValidationError

class Item(models.Model):
    # 1. Прописываем поля из билета
    title = models.CharField(max_length=150, verbose_name="Название книги")
    author = models.CharField(max_length=100, verbose_name="Автор")
    year = models.IntegerField(verbose_name="Год издания")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title # Возвращаем главное текстовое поле

    def clean(self):
        super().clean()
        errors = {}

        # 2. Пишем валидацию из билета
        if self.price is not None and self.price <= 0:
            errors['price'] = 'Цена должна быть строго больше нуля.'

        if self.year is not None and self.year > 2026: # На дворе 2026 год
            errors['year'] = 'Год издания не может быть в будущем.'

        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        self.full_clean() # КРИТИЧЕСКИ ВАЖНО для работы валидации во вьюхах
        super().save(*args, **kwargs)

```

### 2. Меняем поля в форме ➡️ Открой `app/forms.py`

В поле `fields` перечисли новые названия полей из модели:

```python
class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        # Замени на поля из своего билета:
        fields = ['title', 'author', 'year', 'price']

```

### 3. Меняем отображение на сайте ➡️ Открой `app/templates/app/index.html`

Найди глазами блок карточки внутри цикла `{% for obj in items %}` и замени старые переменные на новые:

```html
<div class="card-body">
    <span class="badge bg-secondary mb-2">{{ obj.author }}</span>
    
    <h5 class="card-title fw-bold text-dark">{{ obj.title }}</h5>
    
    <p class="card-text text-muted mb-1">Год: <code>{{ obj.year }}</code></p>
    
    <h4 class="text-primary fw-bold my-3">{{ obj.price }} ₽</h4>
</div>

```

---

## 🚀 ЧАСТЬ 3. Сборка базы и запуск (Последние 5 минут)

Возвращаемся в терминал VS Code и применяем изменения к базе данных:

```bash
# 1. Создаем файлы миграций для новых полей
python manage.py makemigrations

# 2. Применяем миграции к базе данных
python manage.py migrate

# 3. Создаем суперпользователя (Вводи: admin, email пропусти, пароль: admin1234)
python manage.py createsuperuser

# 4. Запускаем тест на 5 баллов (Должен выдать OK)
python manage.py test

```

### 🏁 Включение Production-режима перед сдачей

Когда всё проверено и работает:

1. В файле **`.env`** поменяй `True` на `False`:
```env
DEBUG=False

```


2. В терминале собери статику для корректной работы стилей:
```bash
python manage.py collectstatic

```


*(На вопрос терминала введи `yes` и нажми Enter).*
3. Запускай финальный сервер для проверки преподавателем:
```bash
python manage.py runserver

```



**Всё готово!** Открывай сайт по ссылке `http://127.0.0.1:8000/`. При переходе по ссылкам в корне проекта автоматически создастся файл логов `metrics.log`.

```

```