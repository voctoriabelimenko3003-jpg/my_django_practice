from django.urls import path
from .views import (
    BlogListView, 
    BlogDetailView, 
    BlogCreateView, 
    BlogUpdateView, 
    BlogDeleteView,
)

urlpatterns = [
    path('post/new/', BlogCreateView.as_view(), name='post_new'), # Створення
    path('post/<int:pk>/', BlogDetailView.as_view(), name='post_detail'),
    path('post/<int:pk>/edit/', BlogUpdateView.as_view(), name='post_edit'), # Редагування
    path('post/<int:pk>/delete/', BlogDeleteView.as_view(), name='post_delete'), # Видалення
    path('', BlogListView.as_view(), name='home_blog'),
]