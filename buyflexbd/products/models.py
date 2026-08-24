from django.db import models


class Category(models.Model):
    """Category model to organize different types of products."""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name


class Product(models.Model):
    """Versatile product model capable of handling any physical or digital product."""
    
    class ProductStatus(models.TextChoices):
        DRAFT = 'DRAFT', 'Draft'
        ACTIVE = 'ACTIVE', 'Active'
        OUT_OF_STOCK = 'OUT_OF_STOCK', 'Out of Stock'

    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='products')
    
    # Pricing & Stock
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, help_text="Optional discounted sale price")
    stock = models.PositiveIntegerField(default=0)
    
    # Media
    image = models.ImageField(upload_to='products/', blank=True, null=True, help_text="Main product display image")
    
    # Content & Status
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=ProductStatus.choices, default=ProductStatus.ACTIVE)
    is_featured = models.BooleanField(default=False, help_text="Display on homepage featured sections")
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    @property
    def is_in_stock(self):
        return self.stock > 0