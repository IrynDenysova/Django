from django.db import models


# def get_disc_price_according_orig_price():
#     ...


class Book(models.Model):
    title = models.CharField(max_length=100)  # VarChar(255)
    description = models.TextField()
    price = models.FloatField()
    # discounted_price = models.FloatField() #not null
    # discounted_price = models.FloatField(default=0.0)
    # discounted_price = models.FloatField(default=get_disc_price_according_orig_price)  # DEFAULT 0.0
    discounted_price = models.FloatField(null=True)
    published_date = models.DateField()
    # СВЯЗИ
    author = models.ForeignKey(
        'Author', on_delete=models.SET_NULL, null=True,
        related_name='books')
    # on_delete = models.DO_NOTHING()
    # on_delete = models.PROTECT()
    # on_delete = models.SET_DEFAULT() !!!
    # on_delete = models.SET_NULL() !!!
    # on_delete = models.SET()
    # on_delete = models.CASCADE()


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

class Author(models.Model):
    first_name = models.CharField(max_length=25)
    last_name = models.CharField(max_length=35)
    pseudo = models.CharField(max_length=20)
    bio = models.TextField(null=True)
    email = models.EmailField(null=True)
    website = models.URLField(null=True)
    age = models.PositiveSmallIntegerField(null=True)
    followers_count = models.PositiveIntegerField(null=True)
    posts_count = models.PositiveIntegerField(null=True)
    comments_count = models.PositiveIntegerField(null=True)
    reputation_score = models.DecimalField(max_digits=3, decimal_places=2, null=True)
    monetisation_income = models.DecimalField(max_digits=10, decimal_places=2, null=True)


# BigIntegerField             # [-15_000_000 | 15_000_000]
# IntegerField                # [-1_000_000 | 1_000_000]
# PositiveBigIntegerField     # [0 | 15_000_000]
# PositiveIntegerField        # [1_000_000]
# SmallIntegerField           # [-32_000 | 32_000]
# PositiveSmallIntegerField   # [0 | 32_000]
#
# FloatField                  # 1.1231231232 | 123123123.123232 | 7.313
# DecimalField                # 13.333 | 11.001 | 1.001


class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)  # срабатывает один раз при создании
    updated_at = models.DateTimeField(auto_now=True)  # срабатывает всегда
    reading_time = models.DurationField(null=True)

# РАБОТА СО СВЯЗЯМИ

# models.OneToOneField()  # один ко одному
# models.ManyToManyField  # многие ко многим
# models.ForeignKey()  # один ко многим
