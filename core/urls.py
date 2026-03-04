from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MenuItemViewSet, TableViewSet, ReservationViewSet, InventoryItemViewSet, OrderViewSet

router = DefaultRouter()
router.register('menu', MenuItemViewSet)
router.register('tables', TableViewSet)
router.register('reservations', ReservationViewSet)
router.register('inventory', InventoryItemViewSet)
router.register('orders', OrderViewSet)

urlpatterns = [
    path('', include(router.urls))
]
