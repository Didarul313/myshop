from django.views.generic import TemplateView

class HomeView(TemplateView):
    """
    Class-based view for the homepage.
    Renders home.html which inherits from base.html and includes header/footer.
    """
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        # Call the base implementation first to get a context
        context = super().get_context_data(**kwargs)
        # Add extra context variables if needed
        context['welcome_message'] = 'Welcome back to our platform!'
        return context


class AboutView(TemplateView):
    """Class-based view for the about page."""
    template_name = 'about.html'


class ContactView(TemplateView):
    """Class-based view for the contact page."""
    template_name = 'contact.html'