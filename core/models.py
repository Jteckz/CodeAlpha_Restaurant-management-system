from django.db import models

# Menu Items
class MenuItem(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name

# Inventory
class InventoryItem(models.Model):
    name = models.CharField(max_length=100)
    quantity = models.FloatField()  
    unit = models.CharField(max_length=20)  
    alert_threshold = models.FloatField(default=5)  

    def __str__(self):
        return self.name

# Tables
class Table(models.Model):
    number = models.IntegerField(unique=True)
    capacity = models.IntegerField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"Table {self.number} ({'Available' if self.is_available else 'Occupied'})"

# Reservations
class Reservation(models.Model):
    table = models.ForeignKey(Table, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=100)
    customer_phone = models.CharField(max_length=15)
    reserved_at = models.DateTimeField()
    guests = models.IntegerField()

    def __str__(self):
        return f"{self.customer_name} - Table {self.table.number}"

# Orders
class Order(models.Model):
    table = models.ForeignKey(Table, on_delete=models.SET_NULL, null=True, blank=True)
    items = models.ManyToManyField(MenuItem, through='OrderItem')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return f"Order {self.id} - Table {self.table.number if self.table else 'Takeaway'}"

# Through model for Order Items
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.menu_item.name}"
