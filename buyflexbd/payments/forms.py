from django import forms
from .models import Payment


class ManualPaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['mfs_method', 'sender_phone', 'transaction_id']
        widgets = {
            'mfs_method': forms.Select(attrs={
                'class': 'w-full px-4 py-2.5 bg-gray-50 border border-gray-300 rounded-lg text-gray-900 text-sm focus:ring-2 focus:ring-indigo-500'
            }),
            'sender_phone': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2.5 bg-gray-50 border border-gray-300 rounded-lg text-gray-900 text-sm focus:ring-2 focus:ring-indigo-500',
                'placeholder': 'e.g., 01700000000'
            }),
            'transaction_id': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2.5 bg-gray-50 border border-gray-300 rounded-lg text-gray-900 text-sm focus:ring-2 focus:ring-indigo-500 uppercase',
                'placeholder': 'e.g., 9H8K3L2M1'
            }),
        }