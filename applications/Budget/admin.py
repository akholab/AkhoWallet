from django.contrib import admin
from .models import Budget, Tag, BudgetPlan, BudgetPlanEntry

class BudgetPlanEntryInline(admin.TabularInline):
    model = BudgetPlanEntry
    extra = 0
    readonly_fields = ('amount',)

@admin.register(BudgetPlan)
class BudgetPlanAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'income', 'total_ratio', 'total_amount', 'created_at')
    list_filter = ('user', 'date', 'created_at')
    search_fields = ('user__username', 'date')
    inlines = [BudgetPlanEntryInline]
    readonly_fields = ('total_ratio', 'total_amount', 'created_at')

@admin.register(BudgetPlanEntry)
class BudgetPlanEntryAdmin(admin.ModelAdmin):
    list_display = ('plan', 'budget', 'ratio', 'amount')
    list_filter = ('budget', 'plan__user')
    search_fields = ('plan__user__username', 'budget__name')

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)  # Display tag name in the admin list view
    search_fields = ('name',)  # Enable search by tag name

@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):
    list_display = ('name', 'ratio', 'parent')  # Display name, ratio, and parent in the admin list view
    search_fields = ('name',)  # Enable search by name
    list_filter = ('parent',)  # Add filtering by parent budget
    filter_horizontal = ('tags',)  # Enable horizontal filter for tags
