from django.contrib import admin
from .models import Product, Category, Banner, ProductImage

# 👉 inline ảnh
class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 3   # số ô upload sẵn


# 👉 Product admin
class ProductAdmin(admin.ModelAdmin):
    inlines = [ProductImageInline]


admin.site.register(Product, ProductAdmin)
admin.site.register(Category)
admin.site.register(Banner)