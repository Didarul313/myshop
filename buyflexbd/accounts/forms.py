from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = (
                'w-full px-4 py-2.5 bg-gray-50 border border-gray-300 rounded-lg '
                'text-gray-900 text-sm focus:outline-none focus:ring-2 '
                'focus:ring-indigo-500 focus:border-indigo-500 transition'
            )


class CustomAuthenticationForm(AuthenticationForm):
    """Custom login form with styled inputs for Tailwind CSS."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = (
                'w-full px-4 py-2.5 bg-gray-50 border border-gray-300 rounded-lg '
                'text-gray-900 text-sm focus:outline-none focus:ring-2 '
                'focus:ring-indigo-500 focus:border-indigo-500 transition'
            )