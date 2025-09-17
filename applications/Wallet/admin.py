from django.contrib import admin
from .models import Bank


@admin.register(Bank)
class BankAdmin(admin.ModelAdmin):
    list_display = ['name', 'account_name', 'account_type', 'balance', 'currency', 'is_active', 'user', 'created_at']
    list_filter = ['account_type', 'currency', 'is_active', 'created_at']
    search_fields = ['name', 'account_name', 'user__username']
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['is_active']
    
    fieldsets = (
        ('Account Information', {
            'fields': ('user', 'name', 'account_name', 'account_type')
        }),
        ('Financial Details', {
            'fields': ('account_number', 'balance', 'currency')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
