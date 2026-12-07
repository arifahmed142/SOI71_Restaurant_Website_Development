from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

# Create your models here.

class Category(models.Model):
    code = models.CharField(primary_key=True, max_length=10)
    title = models.CharField(max_length=20, blank=False, null=False)
    
size = ['Small','Medium', 'Large']

class Food(models.Model):
    code = models.CharField(primary_key=True, max_length=10)
    name = models.CharField(max_length=20, blank=False, null=False)
    price = models.FloatField(blank=False, null=False)
    size = models.CharField(max_length=7, blank=False, null=False)
    availibility = models.BooleanField(default=True)
    discount = models.IntegerField(default=0, validators=[MaxValueValidator(100),MinValueValidator(0)])
    Category = models.ForeignKey('Menu.Category', on_delete=models.CASCADE, related_name='Food_category')

