from django.shortcuts import render
from . import models



def all_clothesView(request):
    if request.method == 'GET':
        clothes = models.Products.objects.all()
        return render(request, 'waikiki/all_clothes.html', {'clothes': clothes})


def homeclothesView(request):
    if request.method == 'GET':
        home_clothes = models.Products.objects.filter(tags__name='#domashya odejda')
        return render(request, 'waikiki/home_clothes.html', {'home_clothes':home_clothes})


def accessoriesView(request):
    if request.method == 'GET':
        accessories = models.Products.objects.filter(tags__name='#aksessuary')
        return render(request, 'waikiki/accessories.html', {'accessories':accessories})


def shoesView(request):
    if request.method == 'GET':
        shoes = models.Products.objects.filter(tags__name='#obuv')
        return render(request, 'waikiki/shoes.html', {'shoes':shoes})


def dressView(request):
    if request.method == 'GET':
        dress = models.Products.objects.filter(tags__name='#platya')
        return render(request, 'waikiki/dress.html', {'dress':dress})


def outerwearView(request):
    if request.method == 'GET':
        outerwear = models.Products.objects.filter(tags__name='#verhnya odejda')
        return render(request, 'waikiki/outerwear.html', {'outerwear':outerwear})