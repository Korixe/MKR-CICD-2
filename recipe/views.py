from django.shortcuts import render, get_object_or_404
from .models import Recipe, Category

def main(request):
    random_recipes = Recipe.objects.order_by('?')[:10]
    
    context = {
        'recipes': random_recipes
    }
    return render(request, 'main.html', context)

def category_detail(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    
    recipes = Recipe.objects.filter(category=category)
    
    context = {
        'category': category,
        'recipes': recipes
    }
    return render(request, 'category_detail.html', context)