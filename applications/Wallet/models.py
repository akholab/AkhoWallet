from django.db import models
from django.contrib.auth.models import User


class Bank(models.Model):
    ACCOUNT_TYPES = [
        ('checking', 'Checking'),
        ('savings', 'Savings'),
        ('credit', 'Credit Card'),
        ('investment', 'Investment'),
        ('other', 'Other'),
    ]
    
    CURRENCY_CHOICES = [
        ('USD', 'USD - US Dollar'),
        ('EUR', 'EUR - Euro'),
        ('GBP', 'GBP - British Pound'),
        ('IRR', 'IRR - Iranian Rial'),
        ('IRT', 'IRT - Iranian Toman'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='banks')
    name = models.CharField(max_length=255, help_text="Bank or financial institution name")
    account_name = models.CharField(max_length=255, help_text="Account name or nickname")
    account_type = models.CharField(max_length=20, choices=ACCOUNT_TYPES, default='checking')
    account_number = models.CharField(max_length=50, blank=True, null=True, help_text="Last 4 digits or masked account number")
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default='USD')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        unique_together = ['user', 'name', 'account_name']
    
    def __str__(self):
        return f"{self.name} - {self.account_name} ({self.account_type})"
    
    @property
    def masked_account_number(self):
        """Return masked account number for security"""
        if self.account_number and len(self.account_number) > 4:
            return f"****{self.account_number[-4:]}"
        return self.account_number or "N/A"
