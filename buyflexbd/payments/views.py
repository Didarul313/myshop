from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView
from .forms import ManualPaymentForm
from .models import Payment


class ManualPaymentView(LoginRequiredMixin, CreateView):
    """
    Renders the manual payment form and saves the entry as PENDING.
    """
    model = Payment
    form_class = ManualPaymentForm
    template_name = 'payments/payment.html'
    success_url = reverse_lazy('payments:pending')

    def form_valid(self, form):
        # Automatically attach the logged-in user to the payment
        form.instance.user = self.request.user
        form.instance.status = Payment.PaymentStatus.PENDING
        return super().form_valid(form)


class PaymentPendingView(LoginRequiredMixin, TemplateView):
    """
    Confirmation screen telling the user their order is awaiting admin approval.
    """
    template_name = 'payments/pending.html'