from django.contrib import admin

from .models import BlogMaterials

# Register your models here.
class BlogMaterialsAdmin(admin.ModelAdmin):
    pass

admin.site.register(BlogMaterials, BlogMaterialsAdmin)