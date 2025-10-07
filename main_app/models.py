from django.db import models

# Create your models here.

class Author(models.Model):
    author_id = models.BigAutoField(primary_key=True)
    first_name = models.CharField(max_length=100, null=False) # null=False: means this field CANNOT be null
    is_best_seller = models.BooleanField(default=False)
    age = models.IntegerField(null=True)

    def __str__(self):
        return self.first_name
# Everytime we create a model or change a model than migrate


class Book(models.Model):
    title = models.CharField(max_length=150)
    published_year = models.IntegerField(null=True)
    in_print = models.BooleanField(default=True)

# ForeignKey field means this is a many to one relationship
    author = models.ForeignKey(Author, on_delete=models.SET_NULL, related_name='books', null=True)

    def __str__(self):
        return self.title