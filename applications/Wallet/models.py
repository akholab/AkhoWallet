from django.db import models
from django.contrib.auth.models import User


class BankModel(models.Model):
    """Model representing a bank or financial institution"""
    name = models.CharField(max_length=255, help_text="Bank or financial institution name")
    code = models.CharField(max_length=10, blank=True, null=True, help_text="Bank code or identifier")
    country = models.CharField(max_length=100, default='Iran', help_text="Country where the bank operates")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
        verbose_name = "Bank"
        verbose_name_plural = "Banks"
        constraints = [
            models.UniqueConstraint(
                fields=['name'],
                condition=models.Q(is_active=True),
                name='unique_active_bank_name'
            )
        ]
    
    def __str__(self):
        return self.name


class BankAccountModel(models.Model):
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
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bank_accounts')
    bank = models.ForeignKey(BankModel, on_delete=models.CASCADE, related_name='accounts', null=True, blank=True)
    account_name = models.CharField(max_length=255, help_text="Account name or nickname")
    account_type = models.CharField(max_length=20, choices=ACCOUNT_TYPES, default='checking')
    account_number = models.CharField(max_length=50, blank=True, null=True, help_text="Last 4 digits or masked account number")
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default='IRT')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        unique_together = ['user', 'account_name']  # Simplified constraint for now
        verbose_name = "Bank Account"
        verbose_name_plural = "Bank Accounts"
    
    def __str__(self):
        bank_name = self.bank.name if self.bank else "Unknown Bank"
        return f"{bank_name} - {self.account_name} ({self.account_type})"
    
    @property
    def masked_account_number(self):
        """Return masked account number for security"""
        if self.account_number and len(self.account_number) > 4:
            return f"****{self.account_number[-4:]}"
        return self.account_number or "N/A"
