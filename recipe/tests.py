from django.test import TestCase
from django.urls import reverse
from .models import Recipe, Category

class RecipeViewsTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="test")
        
        for i in range(12):
            Recipe.objects.create(
                title=f"Recipe {i}",
                description="Desc",
                instructions="Inst",
                ingredients="Ingr",
                category=self.category
            )