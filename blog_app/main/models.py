from django.db import models
import uuid
from .utils import blog_directory_path

from users.models import BlogUsers

# Create your models here.
class BlogMaterials(models.Model):
    blog_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, unique=True)
    user = models.ForeignKey(BlogUsers, on_delete=models.CASCADE)
    blog_image = models.ImageField(upload_to=blog_directory_path ,null=False)
    blog_heading = models.CharField(max_length=50, blank=False, default='BLESS BLOGS')
    blog_text = models.TextField(max_length=2000, blank=False)
    date_created = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user}'s post."