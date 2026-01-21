from django.contrib import admin
from .models import Ingredient, MenuItem, RecipeRequirement, Purchase, Customer, Table, Appointment

admin.site.register(Ingredient)
admin.site.register(MenuItem)
admin.site.register(RecipeRequirement)
admin.site.register(Purchase)
admin.site.register(Customer)
admin.site.register(Table)
admin.site.register(Appointment)