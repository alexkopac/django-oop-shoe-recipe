from django.db import models

class Shoe(models.Model):
    GENDER_CHOICES = [
        ('M', 'Мужская'),
        ('W', 'Женская'),
    ]
    
    gender_type = models.CharField(max_length=1, choices=GENDER_CHOICES, verbose_name="Тип")
    shoe_type = models.CharField(max_length=100, verbose_name="Вид обуви")
    color = models.CharField(max_length=50, verbose_name="Цвет")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена (грн)") # Исправлено здесь
    manufacturer = models.CharField(max_length=100, verbose_name="Производитель")
    size = models.FloatField(verbose_name="Размер")

    def __str__(self):
        return f"{self.manufacturer} {self.shoe_type} ({self.get_gender_type_display()})"


class Recipe(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название рецепта")
    author = models.CharField(max_length=100, verbose_name="Автор")
    recipe_type = models.CharField(max_length=100, verbose_name="Тип блюда")
    description = models.TextField(verbose_name="Описание рецепта")
    video_link = models.URLField(verbose_name="Ссылка на видео", blank=True, null=True)
    ingredients = models.TextField(verbose_name="Ингредиенты (каждый с новой строки)")
    cuisine = models.CharField(max_length=100, verbose_name="Кухня")

    def __str__(self):
        return f"{self.title} ({self.cuisine} кухня)"