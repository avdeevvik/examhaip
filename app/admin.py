from django.contrib import admin
from .models import Item

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    # Магия: автоматически выводит вообще все поля модели в список админки
    list_display = [field.name for field in Item._meta.fields]
    
    # Добавим поиск по первому текстовому полю (для удобства)
    search_fields = ('name',) # Замени на 'title' для мероприятий