from django.urls import path

from .views import *
from users.views import about_user as about_user

urlpatterns = [
    path('', home_view, name='home'),
    path('about-user/<users_id>/', about_user, name="about-user")
]