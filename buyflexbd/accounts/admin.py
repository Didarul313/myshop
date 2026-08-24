from django.contrib import admin
from django.utils.html import format_html
from .models import CustomerProfile


@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    """
    Customized Django Admin view for CustomerProfile with avatar thumbnail previews.
    """
    list_display = (
        'avatar_thumbnail',
        'full_name',
        'user',
        'customer_number',
        'phone_number',
        'city',
        'country',
        'created_at',
    )
    list_display_links = ('avatar_thumbnail', 'full_name')
    search_fields = (
        'full_name',
        'customer_number',
        'phone_number',
        'user__username',
        'user__email',
    )
    list_filter = ('country', 'state_province', 'created_at')
    readonly_fields = ('avatar_preview', 'created_at', 'updated_at')

    fieldsets = (
        ('User Association', {
            'fields': ('user',),
        }),
        ('Personal Information & Avatar', {
            'fields': ('full_name', 'customer_number', 'phone_number', 'avatar', 'avatar_preview'),
        }),
        ('Delivery Address Details', {
            'fields': (
                'address_line_1',
                'address_line_2',
                'city',
                'state_province',
                'postal_code',
                'country',
            ),
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    def avatar_thumbnail(self, obj):
        """Renders a small profile picture thumbnail in the list table view."""
        if obj.avatar:
            return format_html('<img src="{}" style="width: 40px; height: 40px; object-fit: cover; border-radius: 50%;" />', obj.avatar.url)
        return "No Avatar"
    avatar_thumbnail.short_description = 'Avatar'

    def avatar_preview(self, obj):
        """Renders a larger avatar preview inside the profile edit form page."""
        if obj.avatar:
            return format_html('<img src="{}" style="max-height: 150px; border-radius: 50%; object-fit: cover;" />', obj.avatar.url)
        return "No Avatar Uploaded"
    avatar_preview.short_description = 'Current Avatar Preview'