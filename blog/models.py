from django.utils import timezone
from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Type(models.Model):
    title = models.CharField(max_length=255, default='')
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class Post(models.Model):
    title = models.CharField(max_length=255, default='')
    slug = models.SlugField(max_length=500, default='')
    body = models.TextField(default='')
    image = models.ImageField(default='') # pillow required
    image_caption = models.CharField(max_length=255, default='')
    is_featured_post = models.BooleanField(default=False)
    is_published = models.BooleanField(default=False)

    # type = models.ForeignKey(Type, on_delete=models.CASCADE, related_name='type_posts', null=True)
    # type = models.ForeignKey(Type, on_delete=models.SET_DEFAULT, related_name='type_posts', null=True)
    type = models.ForeignKey(Type, on_delete=models.SET_NULL, related_name='type_posts', null=True)

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_posts', null=True)

    publish_time = models.DateTimeField(default=timezone.now)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering  = ['-publish_time']

    def __str__(self):
        return self.title