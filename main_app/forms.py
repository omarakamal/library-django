from django import forms
from .models import Author, Book


class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['first_name','is_best_seller']
        error_messages = {
            "first_name": {
                # "max_length": "Keep it short, please."
            }
        }

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title','published_year','in_print','author']


# Exercise 1: do the functionality for update and delete for the books model