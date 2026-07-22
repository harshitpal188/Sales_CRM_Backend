from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404



from .models import Product
from .serializers import ProductSerializer


class ProductListCreateView(APIView):
    def get(self,request):
        qs=Product.objects.all()
        search=request.query_params.get('search')
        if search:
            qs=qs.filter(Product_name__icontains=search)
        serializer=ProductSerializer(qs, many=True)

        return Response(serializer.data)



    def post(self,request):
        serializer=ProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)



class ProductDetailView(APIView):
    permission_classes=[IsAuthenticated]

    def get_object(self,pk):
        return get_object_or_404(Product,pk=pk)

    def get(self,request,pk):
        product=self.get_object(pk)
        return Response(ProductSerializer(product).data)

    def patch(self,request,pk):
        product=self.get_object(pk)
        serializer=ProductSerializer(product,data=request.data,partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self,request,pk):
        product=self.get_object(pk)
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)