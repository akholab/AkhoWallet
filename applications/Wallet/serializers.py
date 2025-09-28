from rest_framework import serializers
from .models import BankModel, BankAccountModel


class BankModelSerializer(serializers.ModelSerializer):
    """Serializer for BankModel"""
    
    class Meta:
        model = BankModel
        fields = ['id', 'name', 'code', 'country', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class BankAccountModelSerializer(serializers.ModelSerializer):
    masked_account_number = serializers.ReadOnlyField()
    bank_name = serializers.SerializerMethodField()
    
    def get_bank_name(self, obj):
        """Get bank name"""
        return obj.bank.name
    
    class Meta:
        model = BankAccountModel
        fields = [
            'id', 'bank', 'bank_name', 'account_name', 'account_type', 
            'account_number', 'masked_account_number', 'balance', 
            'currency', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'masked_account_number', 'bank_name']
    
    def validate_balance(self, value):
        """Ensure balance is not negative"""
        if value is not None and value < 0:
            raise serializers.ValidationError("Balance cannot be negative")
        return value
    
    def validate_account_number(self, value):
        """Basic validation for account number"""
        if value and len(value) < 4:
            raise serializers.ValidationError("Account number must be at least 4 digits")
        return value
    
    def validate(self, attrs):
        """Custom validation for the entire object"""
        # Validate required fields
        if 'account_name' in attrs and not attrs['account_name']:
            raise serializers.ValidationError({"account_name": "Account name is required"})
        if 'bank' in attrs and not attrs['bank']:
            raise serializers.ValidationError({"bank": "Bank is required"})
        return attrs


class BankAccountCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating new bank accounts"""
    
    class Meta:
        model = BankAccountModel
        fields = [
            'bank', 'account_name', 'account_type', 
            'account_number', 'balance', 'currency', 'is_active'
        ]
        extra_kwargs = {
            'bank': {'required': True}  # Bank is now required
        }
    
    def validate_balance(self, value):
        """Ensure balance is not negative"""
        if value < 0:
            raise serializers.ValidationError("Balance cannot be negative")
        return value
    
    def validate_account_number(self, value):
        """Basic validation for account number"""
        if value and len(value) < 4:
            raise serializers.ValidationError("Account number must be at least 4 digits")
        return value
