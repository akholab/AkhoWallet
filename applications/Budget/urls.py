from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BudgetViewSet, TagViewSet, BudgetPlanViewSet

router = DefaultRouter()
router.register('tags', TagViewSet)
router.register('budgets', BudgetViewSet)
router.register('budgetplans', BudgetPlanViewSet, basename='budgetplan')

urlpatterns = [
    path('', include(router.urls)),  # API endpoints for Budget, Tag, and BudgetPlan
]
