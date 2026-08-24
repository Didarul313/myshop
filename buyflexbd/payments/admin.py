from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('user', 'mfs_method', 'sender_phone', 'transaction_id', 'amount', 'status', 'created_at')
    list_filter = ('status', 'mfs_method', 'created_at')
    search_fields = ('transaction_id', 'sender_phone', 'user__username')
    readonly_fields = ('created_at', 'updated_at')
    
    actions = ['approve_payments']

    @admin.action(description='Approve selected MFS payments')
    def approve_payments(self, request, queryset):
        queryset.update(status=Payment.PaymentStatus.APPROVED)