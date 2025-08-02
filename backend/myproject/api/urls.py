from django.urls import path
from .views import get_books, create_book, book_detail

urlpatterns = [
    
    path('', get_books, name='get_books'),
    path('create/', create_book, name='create_books'),
    path('<int:pk>/', book_detail, name='delete_book'),

]