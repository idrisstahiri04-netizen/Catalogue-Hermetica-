from django.contrib import admin

from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at', 'product_count')
    search_fields = ('name', 'description')
    ordering = ('-created_at',)

    def product_count(self, obj):
        return obj.products.count()

    product_count.short_description = 'Nombre de produits'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'author', 'category', 'price', 'stock', 'is_active', 'created_at')
    list_filter = ('category', 'is_active', 'created_at', 'stock')
    search_fields = ('name', 'author', 'description')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ('Informations Livre', {
            'fields': ('name', 'author', 'description', 'category')
        }),
        ('Prix et Stock', {
            'fields': ('price', 'stock', 'is_active')
        }),
        ('Couverture', {
            'fields': ('image',)
        }),
        ('Métadonnées', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
