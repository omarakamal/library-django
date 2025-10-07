from django.shortcuts import render, redirect
from django.urls import reverse
from .models import Author, Book
from .forms import AuthorForm, BookForm
from django.contrib import messages

# Create your views here.

# Adding relationships and additional models
# Auth

def homepage(request):
    
    # print(Author.objects.all()) # gets all the authors for me
    # print(Author.objects.get(first_name='Omar')) # get 1 value from the database based on a condition
    # print(Author.objects.filter(is_best_seller=True)) # gets all the values that match a condition
    # created_author = Author.objects.create(first_name='Zein',is_best_seller=True) # used to create a new Author in the db

    # update object
    # omar_author = Author.objects.get(first_name='Omar')
    # print(omar_author)
    # omar_author.first_name = 'NOT OMAR'
    # omar_author.save()

    # to delete an author:
    # omar_author = Author.objects.get(first_name='NOT OMAR')
    # print(omar_author)
    # omar_author.delete()




    return render(request, 'homepage.html')



# Full CRUD

# Read
def author_list(request):
    all_authors = Author.objects.all()
    return render(request,'authors/all-authors.html',{'all_authors':all_authors})



def author_details(request,id):
    found_author = Author.objects.get(author_id = id)
    return render(request,'authors/author-details.html',{'author':found_author})



# # Create
# Create without django forms
# more basic way of creating with not a lot of validation
# def create_author(request):
#     if request.method == 'POST':
#         print(request.method)
#         print(request.POST) # body of the request

#         # 1. Extract the information from the request
#         author_name = request.POST.get('author_name')
#         is_best_seller = request.POST.get('is_best_seller') == 'on'

#         print(f'Author name {author_name}')
#         print(f'Is best Seller? {is_best_seller}')

#         # 2. Create the author in the db
#         Author.objects.create(first_name = author_name, is_best_seller = is_best_seller)

#         # 3. Redirect the user to the authors page
#         return redirect('/authors')


#     elif request.method == 'GET':
#         print(request.method)
#         return render(request,'authors/author-form.html')
    

from django.contrib.auth.decorators import login_required



# Create
# Create using django forms
# better way of Creating
@login_required # protects my route so only logged in users can see ths
def create_author(request):
    if request.method == 'POST':
      form = AuthorForm(request.POST)
      if form.is_valid(): # validate the inputs from the user
          author = form.save()
          messages.success(request,'Author Successfully Created!')
          return redirect(reverse('author_list'))
      else:
          messages.error(request, 'ERROR: please fill in all fields properly')
          return render(request,'authors/author-form.html',{'form': form})
    elif request.method == 'GET':
        form = AuthorForm()
        return render(request,'authors/author-form.html',{'form': form, 'student_name':'Jumana'})
    


def update_author(request,id):
    author = Author.objects.get(pk = id)

    if request.method == 'POST':
        form = AuthorForm(request.POST, instance=author)
        if form.is_valid():
            author = form.save()
            # return redirect(f'/authors/{author.author_id}')
            return redirect(reverse('author_details', id=author.author_id))
        else:
            return render(request, 'authors/author-form.html',{'form':form})        
    elif request.method == 'GET':

        form = AuthorForm(instance=author) #fills my form with the author that was fetched from the db
        return render(request, 'authors/author-form.html',{'form':form})
    

def delete_author(request,id):
    author = Author.objects.get(pk = id)
    author.delete()
    return redirect(reverse('author_list'))








# CBV: Class Based Views

from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

# auth imports
from django.contrib.auth.forms import UserCreationForm #form to create  new user
from django.contrib.auth.models import User # built in User model

from django.contrib.auth.mixins import LoginRequiredMixin

class AuthorListView(LoginRequiredMixin, ListView):
    model = Author
    template_name='authors/all-authors.html'
    context_object_name = 'all_authors'

class AuthorDetailView(DetailView):
    model = Author
    template_name = 'authors/author-details.html'
    context_object_name = 'author'
    pk_url_kwarg = 'id'


class AuthorCreateView(LoginRequiredMixin, CreateView):
    model=Author
    form_class = AuthorForm
    template_name = 'authors/author-form.html'
    success_url= reverse_lazy('author_list')


class AuthorUpdateView(UpdateView):
    model=Author
    form_class = AuthorForm
    template_name = 'authors/author-form.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('author_list')

class AuthorDeleteView(DeleteView):
    model = Author
    success_url = reverse_lazy('author_list')





class SignUpView(CreateView):
    model = User
    form_class= UserCreationForm
    success_url = '/auth/login'
    template_name = 'registration/sign-up.html'




# CRUD for the books with author

class BookListView(ListView):
    model=Book
    template_name='books/book-list.html'
    context_object_name = 'books'

def book_list(request):
    books = Book.objects.all()
    return render(request, 'books/book-list.html',{'books':books})




class BookCreateView(CreateView):
    model = Book
    template_name = 'books/book-form.html'
    form_class = BookForm
    success_url=reverse_lazy('book_list')



class BookUpdateView(UpdateView):
    model = Book
    template_name = 'books/book-form.html'
    form_class = BookForm
    success_url = reverse_lazy('book_list')