from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404

from .models import Company
from .serializers import CompanySerializer

class CompanyListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        qs = Company.objects.filter(owner=request.user)
        search = request.query_params.get('search')
        if search:
            qs = qs.filter(name__icontains=search)
        serializer = CompanySerializer(qs, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CompanySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(owner=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CompanyDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        return get_object_or_404(Company, pk=pk, owner=user)

    def get(self, request, pk):
        company = self.get_object(pk, request.user)
        return Response(CompanySerializer(company).data)

    def patch(self, request, pk):
        company = self.get_object(pk, request.user)
        serializer = CompanySerializer(company, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        company = self.get_object(pk, request.user)
        company.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)