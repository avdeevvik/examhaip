# 🚀 ШПАРГАЛКА ПО РАЗВЕРТЫВАНИЮ СУБД НА ЭКЗАМЕНЕ

> **ГЛАВНОЕ ПРАВИЛО:** Проект `exam_project` и приложение `app` уже созданы и связаны в этом репозитории. Повторно команды `startproject` и `startapp` писать **НЕ НУЖНО**! Все изменения под билет делаются внутри существующего кода.

---

## 📥 ЧАСТЬ 0. Скачивание проекта на экзамене (Самый первый шаг)

Как только сел(а) за экзаменационный компьютер, открой стандартный терминал Linux (`Ctrl + Alt + T`) и выполни:

```bash
# 1. Создаем папку для экзаменационного проекта
mkdir exam_project

# 2. Переходим в созданную папку
cd exam_project

# 3. Клонируем этот репозиторий (ОБЯЗАТЕЛЬНО С ТОЧКОЙ НА КОНЦЕ ЧЕРЕЗ ПРОБЕЛ!)
git clone [https://github.com/avdeevvik/examhaip.git](https://github.com/avdeevvik/examhaip.git) .

# 4. Открываем проект в редакторе VS Code
code .

Все дальнейшие шаги выполняются строго внутри встроенного терминала VS Code (`Ctrl + ``).
📦 ЧАСТЬ 1. Запуск окружения (Первые 5 минут)

В терминале VS Code выполни команды по очереди:
Bash

# 1. Создаем виртуальное окружение
python3 -m venv venv

# 2. Активируем виртуальное окружение
source venv/bin/activate

# 3. Устанавливаем все необходимые библиотеки
pip install django python-dotenv whitenoise

⚙️ Создание файла конфигурации

В корне проекта (в самой верхней папке, на одном уровне с файлом manage.py) создай файл с именем .env и напиши внутри:
Фрагмент кода

DEBUG=True
SECRET_KEY=exam-super-secret-key-2026

🛠️ ЧАСТЬ 2. Матрица подгонки под билет

Класс Item переименовывать НЕ НАДО, чтобы не ломать маршруты и вьюхи. Просто меняй поля внутри него по этой таблице:
📑 Конструктор полей (app/models.py)
Если в билете...	Пиши в модель (models.py)
Короткий текст (Название, Автор, Город)	name = models.CharField(max_length=150, verbose_name="Название")
Длинный текст (Описание, Комментарий)	description = models.TextField(verbose_name="Описание")
Дробное число (Цена, Стоимость, Рейтинг)	price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
Целое число (Количество, Год, Места)	quantity = models.IntegerField(verbose_name="Количество")
Дата и время (Мероприятие, Старт)	event_date = models.DateTimeField(verbose_name="Дата")
Логика Да/Нет (В наличии, Доступно)	is_active = models.BooleanField(default=True, verbose_name="Статус")
Авто id = models.AutoField(primary_key=True, verbose_name="ID Записи")
🛑 Конструктор валидации (app/models.py ➡️ внутри def clean(self):)

    Проверка числа > 0 (Цена, Количество):
    Python

    if self.price is not None and self.price <= 0:
        errors['price'] = 'Значение должно быть строго больше нуля.'

    Проверка даты (не в прошлом):
    Python

    if self.event_date and self.event_date < timezone.now():
        errors['event_date'] = 'Дата проведения не может быть в прошлом.'

    Проверка длины строки (не менее X символов):
    Python

    if self.name and len(self.name) < 3:
        errors['name'] = 'Название должно содержать минимум 3 символа.'

🔄 ЧАСТЬ 2.5. Что конкретно менять в файлах под билет
1. Модель данных ➡️ app/models.py

Замени содержимое файла, оставив только нужные поля и валидацию из билета. Обязательно возвращай главное поле в __str__:
Python

def __str__(self):
    return self.name # или self.title под твой вариант

2. Форма ➡️ app/forms.py

Просто впиши новые названия полей в список fields:
Python

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ['name', 'category', 'price', 'sku']  # Впиши поля из твоего билета!

3. Главная страница ➡️ app/templates/app/index.html

Найди цикл {% for obj in items %} и внутри него поменяй вывод переменных под поля твоего билета:
HTML

<span class="badge bg-secondary mb-2">{{ obj.category }}</span>
<h5 class="card-title fw-bold text-dark">{{ obj.name }}</h5>
<p class="card-text text-muted mb-1">Код: <code>{{ obj.sku }}</code></p>
<h4 class="text-primary fw-bold my-3">{{ obj.price }} ₽</h4>

🚀 ЧАСТЬ 3. Сборка базы и боевой запуск (Последние 5 минут)

Применяем изменения к базе данных в терминале VS Code:
Bash

# 1. Создаем файлы миграций для новых полей
python manage.py skamigrations # Ой, опечатка! Пиши правильно:
python manage.py makemigrations

# 2. Применяем миграции к базе данных
python manage.py migrate

# 3. Создаем суперпользователя (Вводи: admin, email пропусти, пароль: admin1234)
python manage.py createsuperuser

# 4. Запускаем встроенный тест на 5 баллов (Должен выдать OK)
python manage.py test

🏁 Включение Production-режима перед сдачей

Когда всё проверено в браузере и отлично работает:

    В файле .env измени значение отладки:
    Фрагмент кода

    DEBUG=False

    В терминале собери статику (стили Bootstrap), чтобы они работали без режима разработки:
    Bash

    python manage.py collectstatic

    (На запрос терминала введи yes и нажми Enter).

    Запускай финальный сервер для демонстрации преподавателю:
    Bash

    python manage.py runserver