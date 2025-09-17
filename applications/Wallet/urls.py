from django.urls import path
from . import views

urlpatterns = [
    path('banks/', views.BankListCreateView.as_view(), name='bank-list-create'),
    path('banks/<int:pk>/', views.BankDetailView.as_view(), name='bank-detail'),
    path('banks/summary/', views.bank_summary, name='bank-summary'),
]
