from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name='NAzvanie kategorii')

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name='nazvanie tovara')
    price = models.FloatField(verbose_name='cena')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')


    def __str__(self):
        return f"{self.name} — {self.price}"