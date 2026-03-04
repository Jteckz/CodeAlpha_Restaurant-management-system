from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Order, OrderItem, InventoryItem

@receiver(post_save, sender=Order)
def update_inventory(sender, instance, created, **kwargs):
    if created:
        for order_item in instance.items.all():
            # Assuming inventory item name matches menu item name
            try:
                inventory_item = InventoryItem.objects.get(name=order_item.menu_item.name)
                inventory_item.quantity -= order_item.quantity
                inventory_item.save()
            except InventoryItem.DoesNotExist:
                pass
