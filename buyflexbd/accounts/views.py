from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .forms import CustomUserCreationForm, CustomAuthenticationForm
from .models import CustomerProfile




class UserRegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('accounts:login')

    def form_valid(self, form):
        response = super().form_valid(form)
        CustomerProfile.objects.get_or_create(user=self.object)
        return response


class UserLogoutView(LogoutView):
    next_page = reverse_lazy('accounts:login')


class UserLoginView(LoginView):
    """
    Class-based view for user login utilizing the custom styled form.
    """
    form_class = CustomAuthenticationForm
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        # Redirect user back to home page after successful login
        return reverse_lazy('home')
