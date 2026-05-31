from django.shortcuts import render
from .models import Shoe, Recipe

def main_dashboard(request):
    # Забираем все объекты из базы данных
    all_shoes = Shoe.objects.all()
    all_recipes = Recipe.objects.all()
    
    context = {
        'shoes': all_shoes,
        'recipes': all_recipes
    }
    return render(request, 'catalog/dashboard.html', context)