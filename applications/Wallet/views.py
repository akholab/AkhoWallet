from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Bank
from .serializers import BankSerializer, BankCreateSerializer


class BankListCreateView(generics.ListCreateAPIView):
    """List all banks for the authenticated user or create a new bank"""
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return BankCreateSerializer
        return BankSerializer
    
    def get_queryset(self):
        return Bank.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class BankDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete a bank account"""
    permission_classes = [IsAuthenticated]
    serializer_class = BankSerializer
    
    def get_queryset(self):
        return Bank.objects.filter(user=self.request.user)
    
    def perform_update(self, serializer):
        serializer.save()
    
    def perform_destroy(self, instance):
        # Soft delete by setting is_active to False
        instance.is_active = False
        instance.save()
    
    def patch(self, request, *args, **kwargs):
        """Handle partial updates"""
        return self.partial_update(request, *args, **kwargs)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def bank_summary(request):
    """Get summary statistics for user's banks"""
    banks = Bank.objects.filter(user=request.user)
    
    total_balance = sum(bank.balance for bank in banks)
    account_types = {}
    
    for bank in banks:
        account_type = bank.account_type
        if account_type not in account_types:
            account_types[account_type] = {
                'count': 0,
                'total_balance': 0
            }
        account_types[account_type]['count'] += 1
        account_types[account_type]['total_balance'] += float(bank.balance)
    
    return Response({
        'total_accounts': banks.count(),
        'total_balance': float(total_balance),
        'account_types': account_types
    })
