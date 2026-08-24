from django.contrib.auth.models import User
from django.db import models


class Payment(models.Model):
    class MFSMethod(models.TextChoices):
        BKASH = 'BKASH', 'bKash'
        NAGAD = 'NAGAD', 'Nagad'
        UPAY = 'UPAY', 'Upay'

    class PaymentStatus(models.TextChoices):
        PENDING = 'PENDING', 'Pending Approval'
        APPROVED = 'APPROVED', 'Approved'
        REJECTED = 'REJECTED', 'Rejected'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=29.00)
    
    # MFS Details
    mfs_method = models.CharField(max_length=20, choices=MFSMethod.choices)
    sender_phone = models.CharField(max_length=15, help_text="The phone number you sent money from")
    transaction_id = models.CharField(max_length=100, unique=True, help_text="TrxID received via SMS")
    
    status = models.CharField(
        max_length=20,
        choices=PaymentStatus.choices,
        default=PaymentStatus.PENDING,
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.mfs_method} - TrxID: {self.transaction_id} ({self.status})"