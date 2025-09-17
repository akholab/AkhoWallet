from django.urls import path
from . import views

urlpatterns = [
    path('banks/', views.BankListCreateView.as_view(), name='bank-list-create'),
    path('banks/<int:pk>/', views.BankDetailView.as_view(), name='bank-detail'),
    path('bank-accounts/', views.BankAccountListCreateView.as_view(), name='bank-account-list-create'),
    path('bank-accounts/<int:pk>/', views.BankAccountDetailView.as_view(), name='bank-account-detail'),
    path('bank-accounts/summary/', views.bank_summary, name='bank-summary'),
]
