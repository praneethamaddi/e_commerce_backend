# website/api/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from website.models import Product
from django.shortcuts import get_object_or_404

# Simple serializer (no DRF ModelSerializer required for this small API)
def product_to_dict(p: Product):
    return {
        "id": p.id,
        "name": p.name,
        "description": p.description,
        "price": str(p.price),
        "image_url": p.image.url if p.image else None,
        "available": p.available,
        "created_at": p.created_at.isoformat() if p.created_at else None,
    }

class ProductListAPI(APIView):
    """
    GET /api/products/ -> list of products
    """
    def get(self, request):
        qs = Product.objects.filter(available=True).order_by('-created_at')
        data = [product_to_dict(p) for p in qs]
        return Response(data, status=status.HTTP_200_OK)

class ProductDetailAPI(APIView):
    """
    GET /api/products/<int:pk>/ -> product detail
    """
    def get(self, request, pk):
        p = get_object_or_404(Product, pk=pk, available=True)
        return Response(product_to_dict(p), status=status.HTTP_200_OK)
