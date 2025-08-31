from rest_framework import serializers
from .models import Budget, Tag, BudgetPlan, BudgetPlanEntry

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']

class BudgetSerializer(serializers.ModelSerializer):
    tags = serializers.PrimaryKeyRelatedField(many=True, queryset=Tag.objects.all())
    rest_ratio = serializers.ReadOnlyField()  # Use model property

    class Meta:
        model = Budget
        fields = ['id', 'name', 'ratio', 'tags', 'parent', 'rest_ratio']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Coerce tag IDs to int in case frontend sends them as strings
        orig_to_internal_value = self.fields['tags'].to_internal_value
        def to_internal_value(data):
            if isinstance(data, list):
                data = [int(x) if isinstance(x, str) and x.isdigit() else x for x in data]
            return orig_to_internal_value(data)
        self.fields['tags'].to_internal_value = to_internal_value

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        # If this budget has children, ratio is read-only
        if instance.sub_budgets.exists():
            rep['ratio_read_only'] = True
        else:
            rep['ratio_read_only'] = False
        
        # Add all tags from this budget and its children for search functionality
        all_tag_ids = set(instance.tags.values_list('id', flat=True))
        for child in instance.sub_budgets.all():
            child_tag_ids = child.tags.values_list('id', flat=True)
            all_tag_ids.update(child_tag_ids)
        rep['all_tags'] = list(all_tag_ids)
        
        return rep

    def validate(self, data):
        instance = self.instance
        # Determine if this budget will have children after update
        has_children = False
        if instance:
            # If updating, check if there are any children (excluding self)
            has_children = instance.sub_budgets.exists()
        # Determine if this budget will have a parent after update
        will_have_parent = data.get('parent') is not None if 'parent' in data else (instance.parent is not None if instance else False)
        # If this budget has children (is a parent or middle node), ratio should not be set by user
        if has_children:
            if 'ratio' in data:
                raise serializers.ValidationError('Cannot set ratio for parent budgets. It is calculated from children.')
        return data

class BudgetPlanEntrySerializer(serializers.ModelSerializer):
    budget_name = serializers.CharField(source='budget.name', read_only=True)

    class Meta:
        model = BudgetPlanEntry
        fields = ['id', 'budget', 'budget_name', 'ratio', 'amount']
        read_only_fields = ['id', 'budget_name']  # <-- 'amount' is now writable

class BudgetPlanSerializer(serializers.ModelSerializer):
    entries = BudgetPlanEntrySerializer(many=True)
    total_ratio = serializers.DecimalField(max_digits=5, decimal_places=2, read_only=True)
    total_amount = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)

    class Meta:
        model = BudgetPlan
        fields = ['id', 'user', 'date', 'income', 'created_at', 'entries', 'total_ratio', 'total_amount']
        read_only_fields = ['id', 'created_at', 'user', 'total_ratio', 'total_amount']

    def create(self, validated_data):
        entries_data = validated_data.pop('entries')
        user = self.context['request'].user
        plan = BudgetPlan.objects.create(user=user, **validated_data)
        for entry_data in entries_data:
            BudgetPlanEntry.objects.create(plan=plan, **entry_data)
        return plan
