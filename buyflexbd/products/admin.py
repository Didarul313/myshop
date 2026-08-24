from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'product_thumbnail',
        'name',
        'category',
        'price',
        'stock',
        'status',
        'is_featured',
        'created_at',
    )
    list_display_links = ('product_thumbnail', 'name')
    list_filter = ('status', 'category', 'is_featured', 'created_at')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('price', 'stock', 'status', 'is_featured')
    readonly_fields = ('product_image_preview', 'created_at', 'updated_at')

    fieldsets = (
        ('General Information', {
            'fields': ('name', 'slug', 'category', 'description'),
        }),
        ('Pricing & Inventory', {
            'fields': ('price', 'discount_price', 'stock', 'status', 'is_featured'),
        }),
        ('Product Image', {
            'fields': ('image', 'product_image_preview'),
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    def product_thumbnail(self, obj):
        """Renders a small image preview in the list view table."""
        if obj.image:
            return format_html('<img src="{}" style="width: 45px; height: 45px; object-fit: cover; border-radius: 4px;" />', obj.image.url)
        return "No Image"
    product_thumbnail.short_description = 'Thumbnail'

    def product_image_preview(self, obj):
        """Renders a larger image preview inside the detail edit form."""
        if obj.image:
            return format_html('<img src="{}" style="max-height: 200px; border-radius: 8px;" />', obj.image.url)
        return "No Image Uploaded"
    product_image_preview.short_description = 'Current Image Preview'