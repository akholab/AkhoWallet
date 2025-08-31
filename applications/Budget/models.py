from django.db import models
from django.core.exceptions import ValidationError
from decimal import Decimal
from django.contrib.auth.models import User

class Tag(models.Model):
    name = models.CharField(max_length=100, unique=True)  # Field for tag name

    def __str__(self):
        return self.name

class Budget(models.Model):
    name = models.CharField(max_length=255)  # Field for budget name
    ratio = models.DecimalField(max_digits=5, decimal_places=2)  # Field for ratio
    tags = models.ManyToManyField(Tag, blank=True)  # Many-to-many relationship with Tag
    parent = models.ForeignKey(
        'self', on_delete=models.SET_NULL, blank=True, null=True, related_name='sub_budgets'
    )  # Self-referencing field for multilevel budgeting

    def __str__(self):
        return f'{self.name}({self.ratio})'

    @property
    def rest_ratio(self):
        # Only count parent budgets (budgets without parents) for rest ratio calculation
        parent_budgets = self.__class__.objects.filter(parent__isnull=True)
        total = parent_budgets.aggregate(models.Sum('ratio'))['ratio__sum'] or Decimal('0')
        return round(Decimal('100') - Decimal(total), 2)

    @classmethod
    def get_ordered_with_children(cls):
        """
        Get budgets ordered by ratio with children placed under their parents.
        Returns a list of budgets in hierarchical order.
        """
        # Get all parent budgets (no parent) ordered by ratio
        parent_budgets = cls.objects.filter(parent__isnull=True).order_by('-ratio')
        
        ordered_budgets = []
        for parent in parent_budgets:
            # Add parent
            ordered_budgets.append(parent)
            # Add children of this parent, ordered by ratio
            children = parent.sub_budgets.order_by('-ratio')
            ordered_budgets.extend(children)
        
        return ordered_budgets

    def clean(self):
        qs = self.__class__.objects.exclude(pk=self.pk) if self.pk else self.__class__.objects.all()
        total = qs.aggregate(models.Sum('ratio'))['ratio__sum'] or Decimal('0')
        if Decimal(total) + Decimal(str(self.ratio)) > Decimal('100'):
            raise ValidationError('Sum of all budget ratios cannot exceed 100%.')

    def update_parent_ratio(self):
        parent_id = getattr(self, 'parent_id', None)
        if parent_id:
            parent = self.__class__.objects.get(pk=parent_id)
            total = parent.sub_budgets.aggregate(models.Sum('ratio'))['ratio__sum'] or Decimal('0')
            parent.ratio = total
            parent.save(update_fields=['ratio'])

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.update_parent_ratio()

    def delete(self, *args, **kwargs):
        parent_id = getattr(self, 'parent_id', None)
        super().delete(*args, **kwargs)
        if parent_id:
            parent = self.__class__.objects.get(pk=parent_id)
            total = parent.sub_budgets.aggregate(models.Sum('ratio'))['ratio__sum'] or Decimal('0')
            parent.ratio = total
            parent.save(update_fields=['ratio'])

class BudgetPlan(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='budget_plans')
    date = models.DateField()
    income = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.date} - {self.income}"

    @property
    def total_ratio(self):
        return self.entries.aggregate(models.Sum('ratio'))['ratio__sum'] or 0

    @property
    def total_amount(self):
        return self.entries.aggregate(models.Sum('amount'))['amount__sum'] or 0

class BudgetPlanEntry(models.Model):
    plan = models.ForeignKey(BudgetPlan, on_delete=models.CASCADE, related_name='entries')
    budget = models.ForeignKey(Budget, on_delete=models.CASCADE)
    ratio = models.DecimalField(max_digits=5, decimal_places=2)
    amount = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.plan} - {self.budget.name}: {self.ratio}% = {self.amount}"
