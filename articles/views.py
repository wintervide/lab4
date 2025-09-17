from django.shortcuts import render
from .models import Article
from django.http import Http404

# Страница со всеми статьями
def archive(request):
    return render(request, 'archive.html', {'posts': Article.objects.all()})

# Страница отдельной статьи
def get_article(request, article_id):
    try:
        article = Article.objects.get(id=article_id)
        return render(request, 'article.html', {'article': article})
    except Article.DoesNotExist:
        raise Http404("Статья не найдена")
