from django.shortcuts import render, get_object_or_404

from .models import BlogUsers

# Create your views here.
def about_user(request, users_id):
    author_info = get_object_or_404(BlogUsers, pk=users_id)
    context = {
        'author_info': author_info,
    }
    return render(request,'about.html', context)









