from django.urls import path
from . import views

urlpatterns = [
    # FBV
    path('' , views.homepage, name='homepage'),
    # path('authors/',views.author_list, name='author_list'),
    path('authors/<int:id>/',views.author_details, name='author_details'),
    path('authors/create/', views.create_author, name='author_create'),
    path('authors/<int:id>/edit', views.update_author, name='edit_author'),
    # path('authors/<int:id>/delete',views.delete_author, name='delete_author'),
   


#    CBV
    path('authors/',views.AuthorListView.as_view(), name='author_list'),
    path('authors/<int:id>/', views.AuthorDetailView.as_view(),  name='author_details'),
    # path('authors/create/', views.AuthorCreateView.as_view(), name='author_create'),
    # path('authors/<int:id>/edit', views.AuthorUpdateView.as_view(),  name='edit_author'),
    path('authors/<int:id>/delete/',views.AuthorDeleteView.as_view(), name='delete_author'),
    path('auth/signup/', views.SignUpView.as_view(), name='signup'),


    # book views
    path('books/', views.BookListView.as_view(), name='book_list'),
    path('books/create/',views.BookCreateView.as_view(), name='book_create'),
    path('books/<int:pk>/update',views.BookUpdateView.as_view(), name='book_update'),



]


