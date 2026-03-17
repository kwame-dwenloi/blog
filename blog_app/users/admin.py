from django.contrib import admin


from .models import BlogUsers

# Register your models here.
class BlogUsersAdmin(admin.ModelAdmin):
    pass

admin.site.register(BlogUsers, BlogUsersAdmin)