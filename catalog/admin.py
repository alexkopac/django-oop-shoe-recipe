from django.contrib import admin
from .models import Shoe, Recipe

@admin.register(Shoe)
class ShoeAdmin(admin.ModelAdmin):
    list_display = ('manufacturer', 'shoe_type', 'size', 'color', 'price')

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('title', 'cuisine', 'recipe_type', 'author')