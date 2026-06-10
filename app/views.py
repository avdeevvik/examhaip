from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import Item
from .forms import ItemForm

# Обязательный эндпоинт для теста
def ping(request):
    return JsonResponse({'status': 'ok'})

# 1. ЧТЕНИЕ: Показываем все элементы на главной
def item_list(request):
    items = Item.objects.all().order_by('-id') # Свежие записи будут первыми
    return render(request, 'app/index.html', {'items': items})

# 2. СОЗДАНИЕ: Форма добавления нового элемента
def item_create(request):
    if request.method == 'POST':
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save() # Благодаря full_clean() в модели, тут сработает жесткая валидация
            return redirect('index')
    else:
        form = ItemForm()
    return render(request, 'app/form.html', {'form': form})

# 3. РЕДАКТИРОВАНИЕ: Изменение существующего элемента по id (pk)
def item_update(request, pk):
    item = get_object_or_404(Item, pk=pk) # Если id не существует — автоматически вернет HTTP 404
    if request.method == 'POST':
        form = ItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = ItemForm(instance=item)
    return render(request, 'app/form.html', {'form': form, 'object': item})

# 4. УДАЛЕНИЕ: Запрос подтверждения и удаление записи
def item_delete(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('index')
    return render(request, 'app/confirm_delete.html', {'object': item})