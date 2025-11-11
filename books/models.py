from django.db import models
from django.contrib.auth.models import User

class Book(models.Model):
    GENRE = (
        ('Фантастика', 'Фантастика'),
        ('Ужасы', 'Ужасы'),
        ('Драма', 'Драма'),
        ('Роман', 'Роман'),
        ('Фэнтези', 'Фэнтези'),
        ('История', 'История'),
    )

    title = models.CharField(max_length=100, verbose_name='nazvanie')
    image = models.ImageField(upload_to='media/', verbose_name='oblojka')
    description = models.TextField(verbose_name='Annotaciya')
    director = models.CharField(max_length=100, verbose_name='avtor', default='Иванов Иван')
    genre = models.CharField(max_length=100, choices=GENRE, verbose_name='janr')
    country = models.CharField(max_length=100, default='usa', verbose_name='strana')
    pages = models.PositiveIntegerField(verbose_name='kol-vo stranic', default=400)
    age = models.PositiveIntegerField(verbose_name='vozrast', default=16)
    language = models.CharField(max_length=100, verbose_name='language')
    publishing_house = models.CharField(max_length=100, verbose_name='izdatelstvoa')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'

class Reviews(models.Model):
    MARK = (
        ('1','1'),
        ('2','2'),
        ('3','3'),
        ('4','4'),
        ('5','5')
    )
    choice_book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='Otzivi')
    name_user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='User')
    mark = models.CharField(max_length=100, choices=MARK, default='1')
    comments = models.TextField()

    def __str__(self):
        return f'{self.choice_book}-{self.mark}'
