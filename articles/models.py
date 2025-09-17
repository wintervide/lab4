from django.db import models
from django.contrib.auth.models import User

class Article(models.Model):
    title = models.CharField(max_length=200)  # заголовок
    author = models.ForeignKey(User, on_delete=models.CASCADE)  # автор
    text = models.TextField()  # текст статьи
    created_date = models.DateTimeField(auto_now_add=True)  # дата создания

    def get_excerpt(self):
        return self.text[:140]  # первые 140 символов текста

    def __str__(self):
        return self.title
