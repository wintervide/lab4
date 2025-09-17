from django.contrib import admin
from django.urls import path, re_path
from articles import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Главная страница со всеми статьями
    path('', views.archive, name='archive'),

    # Страница отдельной статьи
    re_path(r'^article/(?P<article_id>\d+)/$', views.get_article, name='get_article'),
]
