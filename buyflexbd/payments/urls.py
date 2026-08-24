from django.urls import path
from .views import ManualPaymentView, PaymentPendingView

app_name = 'payments'

urlpatterns = [
    path('', ManualPaymentView.as_view(), name='checkout'),
    path('pending/', PaymentPendingView.as_view(), name='pending'),
]