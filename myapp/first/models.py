from django.db import models
from django.contrib import admin

class Car(models.Model):
    brand = models.CharField(max_length=50, help_text="Car brand name")
    model_name = models.CharField(max_length=100)
    price = models.IntegerField()
    year = models.IntegerField()
    fuel_type = models.CharField(max_length=20)
    owner_email = models.EmailField()

class CarAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model_name', 'price', 'year', 'fuel_type', 'owner_email')

