from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()

router.register('products', ProductViewSet)
router.register('categories', CategoryViewSet)
router.register('orders', OrderViewSet)
router.register('reviews', ReviewViewSet)

urlpatterns = router.urls