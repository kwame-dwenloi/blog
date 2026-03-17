from django.db import models
import uuid

from .utils import user_directory_path

from django.contrib.auth.models import User

# Create your models here.
class BlogUsers(models.Model):
    user_id = models.UUIDField(primary_key=True, unique=True, editable=False, default=uuid.uuid1)
    user_profile = models.OneToOneField(User, on_delete=models.CASCADE)
    username = models.CharField(max_length=17)
    user_bio = models.TextField(max_length=90)
    user_image = models.ImageField(upload_to= user_directory_path, null=False)
    date_joined = models.DateField(auto_now_add=True)
    time_joined = models.TimeField(auto_now_add=True)
    user_fullname = models.CharField(max_length=24)

    def __str__(self):
        return f"{self.username}"
