from django.shortcuts import render

# Create your views here.
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404

from .models import Contact
from .serializers import ContactSerializer


class ContactListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        qs = Contact.objects.filter(owner=request.user)
        search = request.query_params.get('search')
        if search:
            qs = qs.filter(first_name__icontains=search) | qs.filter(last_name__icontains=search)
        serializer = ContactSerializer(qs, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ContactSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(owner=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class ContactDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        return get_object_or_404(Contact, pk=pk, owner=user)

    def get(self, request, pk):
        contact = self.get_object(pk, request.user)
        return Response(ContactSerializer(contact).data)

    def patch(self, request, pk):
        contact = self.get_object(pk, request.user)
        serializer = ContactSerializer(contact, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        contact = self.get_object(pk, request.user)
        contact.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)