from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=100)  # VarChar(255)
    description = models.TextField()
    price = models.FloatField()
    published_date = models.DateField()

# Миграции и управление моделями отвечают ИСКЛЮЧИТЕЛЬНО ЗА DDL категорию запросов

# DDL query -> Data Definition Language
# DML query -> Data Manipulation Language


# """ Create table if not exists 'manage_app_book'
# (
#     id ...
#     title VARCHAR(100) NOT NULL,,
#     description TEXT NOT NULL,
#     published_date DATE,
#     )
#     """
