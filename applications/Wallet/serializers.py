from rest_framework import serializers
from .models import Bank


class BankSerializer(serializers.ModelSerializer):
    masked_account_number = serializers.ReadOnlyField()
    
    class Meta:
        model = Bank
        fields = [
            'id', 'name', 'account_name', 'account_type', 
            'account_number', 'masked_account_number', 'balance', 
            'currency', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'masked_account_number']
    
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
        # Only validate required fields if they are present in the data
        if 'name' in attrs and not attrs['name']:
            raise serializers.ValidationError({"name": "Bank name is required"})
        if 'account_name' in attrs and not attrs['account_name']:
            raise serializers.ValidationError({"account_name": "Account name is required"})
        return attrs


class BankCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating new bank accounts"""
    
    class Meta:
        model = Bank
        fields = [
            'name', 'account_name', 'account_type', 
            'account_number', 'balance', 'currency', 'is_active'
        ]
    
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
