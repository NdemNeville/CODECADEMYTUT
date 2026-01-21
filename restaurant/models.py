from django.db import models
from django.utils import timezone
from django.core.validators import ValidationError

"""
  Model representing ingredients in the inventory.
  """
class Ingredient(models.Model):
    name = models.CharField(max_length=255, unique=True)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=10)
    unit_price = models.DecimalField(max_digits=5, decimal_places=2)


    def clean(self):
        if self.quantity < 0:
            raise ValidationError("Quantity cannot be negative")

    def __str__(self):
        return f"{self.name} ({self.quantity} {self.unit} - ${self.unit_price}/{self.unit}"

"""
  Model representing menu items in the inventory.
  """
class MenuItem(models.Model):

    MENU_CATEGORIES = [
        ('fruits', 'Fruits'),
        ('vegetables', 'Vegetables'),
        ('proteins', 'Proteins'),
        ('dairy', 'Dairy'),
        ('grains', 'Grains')
    ]
    photo = models.ImageField(upload_to='restaurant/', null=True, blank=True)
    title = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=5, decimal_places=2)
    #category = models.CharField(max_length=255, blank=False, choices=MENU_CATEGORIES)

    def __str__(self):
        return f"{self.title} - {self.description} - ${self.price}"

"""
    Model representing the ingredients required for a menu item.
        menu_item (MenuItem): The menu item that requires the ingredient.
        ingredient (Ingredient): The ingredient required by the menu item.
        quantity (float): The quantity of the ingredient required.
    """
class RecipeRequirement(models.Model):
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)

    def clean(self):
        if self.quantity < 0:
            raise ValidationError("Quantity cannot be negative")

    def __str__(self):
        return f"{self.menu_item.title} - {self.ingredient.name} ({self.quantity})"


class Purchase(models.Model):
    """
    Model to store purchase logs.
    Attributes:
      payment_method (str): Method used to make the payment.
      id (int): Unique identifier for the purchase log.
              customer_name (str): Name of the customer who made the purchase.
        timestamp (datetime): Date and time of the purchase.
        items_purchased (str): List of items purchased by the customer.
        total_cost (float): Total cost of the purchase.
    """

    PAYMENT_METHODS = [
        ('cash', 'Cash'),
        ('card', 'Card'),
        ('mobile', 'Mobile Payment')
    ]

    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=255)
    timestamp = models.DateTimeField(default=timezone.now)
    item_purchased = models.TextField()
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=255, choices=PAYMENT_METHODS)


    def __str__(self):
        return f"{self.menu_item.title} purchased by {self.customer_name} - at {self.timestamp} for ${self.cost} and paid by {self.payment_method}"


"""
 model for registering customers in the restaurant
  """
class Customer(models.Model):
    TITLE_CHOICES = [
        ('mr', 'Mr.'),
        ('mrs', 'Mrs'),
        ('miss', 'Miss'),
        ('dr', 'Dr')

    ]
    title = models.CharField(max_length=5, choices=TITLE_CHOICES)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.EmailField(max_length=255, unique=True)
    phone = models.CharField(max_length=20)
    destination = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.title} {self.first_name} {self.last_name}"


"""
 model for creating table classes in the restaurant
  """
class Table(models.Model):
    TABLE_CATEGORIES =[
        ('vip', 'VIP'),
        ('classic', 'Classic'),
        ('standard', 'Standard')
    ]
    TABLE_STATUS = [
        ('available', 'Available'),
        ('taken', 'Taken')
    ]
    category = models.CharField(max_length=25, choices=TABLE_CATEGORIES, unique=True, default="classic")
    status = models.CharField(max_length=25, choices=TABLE_STATUS, default="available")

    def clean(self):
        if self.category not in [category[0] for category in self.TABLE_CATEGORIES]:
            raise ValidationError({'category': 'Invalid category! Only "VIP", "Classic" or "Standard" are allowed.'})

    def __str__(self):
        return f"{self.category} Table - {self.status}"


"""
 model for booking appointments/orders in the restaurant
  """
class Appointment(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    table = models.ForeignKey(Table, on_delete=models.CASCADE)
    location = models.CharField(max_length=255)
    appointment_date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.customer} ordered {self.menu_item.title} at {self.location}"


class Bar(models.Model):
    CATEGORY_LIST = [
        ('wine', 'Wine'),
        ('whiskey', 'Whiskey'),
        ('beer', 'Beer'),
        ('juice', 'Juice')
    ]
    title = models.CharField(max_length=50, unique=True)
    category = models.CharField(max_length=7, choices=CATEGORY_LIST)

    def __str__(self):
        return f"{self.title} - {self.get_category_display()}"

    class Meta:
        verbose_name = 'Bar'
        verbose_name_plural = 'Bars'


#model for tracking orders
def default_menu_item():
    item = MenuItem.objects.filter(title='Django Djaffa Cake').first()
    return item.id if item else None
class Order(models.Model):
    STATUS_LIST = [
        ('pending', 'Pending'), # Order received, but not yet processed.
        ('in-progress', 'In-progress'), # Order is being prepared or cooked.
        ('ready', 'Ready'), # Order is ready for pickup or delivery.
        ('delivered', 'Delivered'), # Order has been delivered to the customer.
        ('cancelled', 'Cancelled'), # Order has been cancelled by the customer or restaurant.
        ('on-hold', 'On-hold') # Order is on hold due to issues with payment or inventory.
    ]

    customer_name = models.CharField(max_length=255)
    menu = models.ForeignKey(MenuItem, on_delete=models.CASCADE, default=default_menu_item)
    drinks = models.ForeignKey(Bar, on_delete=models.CASCADE, null=True, blank=True)
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=11, choices=STATUS_LIST, default='pending')

    def __str__(self):
        return (
            f"Order for {self.menu}:"
            f"Ordered by {self.customer_name} - "
            f"Date: {self.order_date} - "
            f"Status: {self.get_status_display()}"
        )

    class Meta:
        verbose_name = 'Order'
        verbose_name_plural = 'Orders'

