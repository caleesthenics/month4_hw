from django.urls import path
from . import views

urlpatterns = [
    path('all_clothes/', views.all_clothesView, name='all_clothes'),
    path('home_clothes/', views.homeclothesView, name='home_clothes'),
    path('accessories/', views.accessoriesView, name='accessories'),
    path('shoes/', views.shoesView, name='shoes'),
    path('dress/', views.dressView, name='dress'),
    path('outerwear/', views.outerwearView, name='outerwear'),
]