from django.urls import path
from . import views

app_name = 'books'

urlpatterns = [
    path('', views.BookListView.as_view(), name='book_list'),
    path('book/<int:book_id>/edit/', views.book_edit, name='book_edit'),
]

