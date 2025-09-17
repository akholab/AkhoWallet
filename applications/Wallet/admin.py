from django.contrib import admin
from .models import BankModel, BankAccountModel


@admin.register(BankModel)
class BankModelAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'country', 'is_active', 'created_at']
    list_filter = ['country', 'is_active', 'created_at']
    search_fields = ['name', 'code']
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['is_active']
    
    fieldsets = (
        ('Bank Information', {
            'fields': ('name', 'code', 'country')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(BankAccountModel)
class BankAccountModelAdmin(admin.ModelAdmin):
    list_display = ['account_name', 'bank', 'account_type', 'balance', 'currency', 'is_active', 'user', 'created_at']
    list_filter = ['account_type', 'currency', 'is_active', 'bank', 'created_at']
    search_fields = ['account_name', 'user__username', 'bank__name']
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['is_active']
    
    fieldsets = (
        ('Account Information', {
            'fields': ('user', 'bank', 'account_name', 'account_type')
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
