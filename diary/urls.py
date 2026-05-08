from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('diary/', views.diary_page, name='diary'), 
    path('about/', views.about, name='about'),
    path('search/', views.search, name='search'),
]