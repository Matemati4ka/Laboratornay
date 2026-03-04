from django.contrib import admin
from .models import Article

class ArticleAdmin(admin.ModelAdmin):
    # Какие колонки показывать в таблице админки
    list_display = ('title', 'author', 'get_excerpt', 'created_date')

# Регистрируем модель в админке
admin.site.register(Article, ArticleAdmin)