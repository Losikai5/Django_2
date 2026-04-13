from django.urls import path
from . import views
urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.index, name='about'),
    path('destination/', views.index, name='destination'),
    path('destination-details/', views.index, name='destination_details'),
    path('elements/', views.index, name='elements'),
    path('blog/', views.index, name='blog'),
    path('single-blog/', views.index, name='single_blog'),
    path('contact/', views.index, name='contact'),
]