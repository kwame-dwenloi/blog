from django.shortcuts import render

from .models import BlogUsers

# Create your views here.
def about_user(request, users_id):
    author_info = BlogUsers.objects.filter(user_id=users_id)
    context = {
        'author_info': author_info,
    }
    return render(request,'about.html', context)









