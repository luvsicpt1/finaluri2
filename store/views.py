from rest_framework import viewsets
from rest_framework.response import Response
from django.core.cache import cache

from .models import *
from .serializers import *


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def list(self, request, *args, **kwargs):
        cache_key = 'product_list'

        data = cache.get(cache_key)

        if not data:
            queryset = Product.objects.all()
            serializer = ProductSerializer(queryset, many=True)
            data = serializer.data
            cache.set(cache_key, data, timeout=60)

        return Response(data)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer