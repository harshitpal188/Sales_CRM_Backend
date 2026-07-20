from rest_framework import serializers
from .models import Contact

class ContactSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source='owner.username', read_only=True)
    company_name = serializers.CharField(source='company.name', read_only=True)
    class Meta:
        model = Contact
        fields = (
            'id', 'first_name', 'last_name', 'title', 'email',
            'company', 'company_name', 'mobile', 'description',
            'owner', 'owner_name', 'created_at', 'updated_at',
        )
        read_only_fields = ('owner', 'created_at', 'updated_at')