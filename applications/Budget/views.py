from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Budget, Tag, BudgetPlan
from .serializers import BudgetSerializer, TagSerializer, BudgetPlanSerializer

class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer

class BudgetViewSet(viewsets.ModelViewSet):
    queryset = Budget.objects.all()
    serializer_class = BudgetSerializer

    def get_queryset(self):
        # Return a queryset for detail views (required for PUT/PATCH/DELETE)
        return Budget.objects.all()

    def list(self, request, *args, **kwargs):
        # Use custom ordering for the list view only
        queryset = Budget.get_ordered_with_children()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def with_tags(self, request):
        """
        Get budgets with their tags for search functionality.
        This allows finding parents when searching by child tags.
        """
        budgets = self.get_queryset()
        serializer = self.get_serializer(budgets, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def search(self, request):
        """
        Search budgets by tags.
        Returns budgets that have the specified tags, including parents of children with those tags.
        """
        tag_ids = request.query_params.getlist('tags')
        if not tag_ids:
            return Response([])
        
        # Convert to integers
        try:
            tag_ids = [int(tag_id) for tag_id in tag_ids]
        except ValueError:
            return Response({'error': 'Invalid tag IDs'}, status=400)
        
        # Find budgets that have any of the specified tags
        budgets_with_tags = Budget.objects.filter(tags__id__in=tag_ids).distinct()
        
        # Also find parent budgets of children that have the specified tags
        parent_budgets = Budget.objects.filter(
            sub_budgets__tags__id__in=tag_ids
        ).distinct()
        
        # Combine and order results
        all_budgets = list(budgets_with_tags) + list(parent_budgets)
        unique_budgets = list({budget.id: budget for budget in all_budgets}.values())
        
        # Order by ratio
        unique_budgets.sort(key=lambda x: x.ratio, reverse=True)
        
        serializer = self.get_serializer(unique_budgets, many=True)
        return Response(serializer.data)

class BudgetPlanViewSet(viewsets.ModelViewSet):
    serializer_class = BudgetPlanSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return BudgetPlan.objects.filter(user=self.request.user).order_by('-date', '-created_at')

    def perform_create(self, serializer):
        serializer.save()
