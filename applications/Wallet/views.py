from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import BankModel, BankAccountModel
from .serializers import BankModelSerializer, BankAccountModelSerializer, BankAccountCreateSerializer


class BankListCreateView(generics.ListCreateAPIView):
    """List all banks or create a new bank"""
    permission_classes = [IsAuthenticated]
    serializer_class = BankModelSerializer
    queryset = BankModel.objects.filter(is_active=True)
    
    def perform_create(self, serializer):
        bank_name = serializer.validated_data.get('name')
        
        # Check if there's an inactive bank with the same name
        inactive_bank = BankModel.objects.filter(name=bank_name, is_active=False).first()
        
        if inactive_bank:
            # Reactivate the existing bank with new data
            inactive_bank.is_active = True
            inactive_bank.code = serializer.validated_data.get('code', inactive_bank.code)
            inactive_bank.country = serializer.validated_data.get('country', inactive_bank.country)
            inactive_bank.save()
            
            # Update the serializer instance to return the reactivated bank
            serializer.instance = inactive_bank
        else:
            # Create a new bank
            serializer.save()


class BankDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete a bank"""
    permission_classes = [IsAuthenticated]
    serializer_class = BankModelSerializer
    queryset = BankModel.objects.filter(is_active=True)
    
    def perform_destroy(self, instance):
        # Soft delete by setting is_active to False
        instance.is_active = False
        instance.save()


class BankAccountListCreateView(generics.ListCreateAPIView):
    """List all bank accounts for the authenticated user or create a new bank account"""
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return BankAccountCreateSerializer
        return BankAccountModelSerializer
    
    def get_queryset(self):
        return BankAccountModel.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class BankAccountDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete a bank account"""
    permission_classes = [IsAuthenticated]
    serializer_class = BankAccountModelSerializer
    
    def get_queryset(self):
        return BankAccountModel.objects.filter(user=self.request.user)
    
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
    """Get summary statistics for user's bank accounts"""
    bank_accounts = BankAccountModel.objects.filter(user=request.user)
    
    total_balance = sum(account.balance for account in bank_accounts)
    account_types = {}
    
    for account in bank_accounts:
        account_type = account.account_type
        if account_type not in account_types:
            account_types[account_type] = {
                'count': 0,
                'total_balance': 0
            }
        account_types[account_type]['count'] += 1
        account_types[account_type]['total_balance'] += float(account.balance)
    
    return Response({
        'total_accounts': bank_accounts.count(),
        'total_balance': float(total_balance),
        'account_types': account_types
    })
