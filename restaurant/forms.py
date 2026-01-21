from django import forms
from . models import Ingredient, MenuItem, RecipeRequirement, Purchase, Customer, Table, Appointment
from datetime import datetime


#form class for creating/adding new ingredients into the inventory
class IngredientCreateForm(forms.ModelForm):
    class Meta:
        model = Ingredient
        fields = ['name', 'quantity', 'unit', 'unit_price']


#form class for updating/modifying ingredients in the inventory
class IngredientUpdateForm(forms.ModelForm):
    class Meta:
        model = Ingredient
        fields = ('name', 'quantity', 'unit', 'unit_price')


#form class for deleting/removing ingredients from the inventory
class IngredientDeleteForm(forms.ModelForm):
    class Meta:
        model = Ingredient
        fields = ('name', 'quantity', 'unit', 'unit_price')

#form class for creating new menu_items in the inventory
class MenuItemCreateForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ('photo', 'title', 'description', 'price')


# form class for updating menu_item in the inventory
class MenuItemUpdateForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ('photo', 'title', 'description', 'price')


# form class for deleting/removing menu_item from the inventory
class MenuItemDeleteForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ('photo', 'title', 'description', 'price')


#form class for creating Recipe_Requirement in the inventory
class RecipeRequirementCreateForm(forms.ModelForm):
    class Meta:
        model = RecipeRequirement
        fields = ('menu_item', 'ingredient', 'quantity')


#form class for creating Purchases from the inventory
class PurchaseCreateForm(forms.ModelForm):
    class Meta:
        model = Purchase
        fields = ('menu_item', 'customer_name', 'timestamp', 'cost', 'payment_method')


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ('customer', 'menu_item', 'table', 'location', 'appointment_date')
        widgets = {'appointment_date': forms.DateTimeInput(attrs={'type': 'datetime-local', 'min': datetime.now().strftime('%Y-%m-%dT%H:%M')})}


class ContactForm(forms.Form):
    class Meta:
        name = forms.CharField(max_length=255)
        email = forms.EmailField()
        phone = forms.CharField(max_length=20, required=False)
        message = forms.CharField(widget=forms.Textarea)