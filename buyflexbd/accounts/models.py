from django.contrib.auth.models import User
from django.db import models
from django.templatetags.static import static


class CustomerProfile(models.Model):
    """
    Standard customer profile model for personal details, delivery information, and user avatar.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='customer_profile')
    
    # Personal Info & Profile Picture
    full_name = models.CharField(max_length=150, blank=True)
    customer_number = models.CharField(max_length=50, unique=True, blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, help_text="Upload profile picture")
    
    # Delivery Address Details
    address_line_1 = models.CharField(max_length=255, blank=True)
    address_line_2 = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100, blank=True)
    state_province = models.CharField(max_length=100, blank=True)
    postal_code = models.CharField(max_length=20, blank=True)
    country = models.CharField(max_length=100, blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.full_name or self.user.username} ({self.customer_number or 'No ID'})"

    @property
    def get_avatar_url(self):
        """Returns the uploaded avatar or defaults to the static placeholder image."""
        if self.avatar and hasattr(self.avatar, 'url'):
            return self.avatar.url
        return static('images/default_avatar.webp')