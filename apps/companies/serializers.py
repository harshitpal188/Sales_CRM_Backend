from rest_framework import serializers
from .models import Company

class CompanySerializer(serializers.ModelSerializer):
    owner_name=serializers.CharField(source='owner.username',read_only=True)

    class Meta:
        model=Company
        fields=(
            'id', 'name', 'phone', 'website', 'description',
            'owner', 'owner_name', 'created_at', 'updated_at',
        )
        read_only_fields = ('owner', 'created_at', 'updated_at')