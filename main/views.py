from django.shortcuts import render

from .models import BlogMaterials

from users.models import BlogUsers

# Create your views here.
def home_view(request):
    blog_materials = BlogMaterials.objects.all()
    blog_users = BlogUsers.objects.all()
    context = {
        'blog_materials': blog_materials,
        'blog_users': blog_users,
    }
    return render(request, 'main/home.html', context)

