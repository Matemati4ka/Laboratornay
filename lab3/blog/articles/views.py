from django.shortcuts import render
from .models import Article

def archive(request):
    all_articles = Article.objects.all()
    
    return render(request, 'archive.html', {"posts": all_articles})