from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model=Product
        fields=(
            'Product_name',
            'Product_Code',
            'Unit_price',
            'Description',
            'Product_category',
            'created_at',
            'updated_at'
        )
        read_only_fields=(
            'created_at',
            'updated_at'
        )


    