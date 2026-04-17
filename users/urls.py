from django.urls import path

from .views import about_user

urlpatterns = [
    path('about-user/<users_id>/', about_user, name="about-user")
]

