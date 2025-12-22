from django.utils import timezone
from django.db import models
from django.contrib.auth.models import User
from django_summernote.fields import SummernoteTextField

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
    body = models.TextField()
    # body = SummernoteTextField()
    image = models.ImageField(default='', blank=True, null=True) # pillow required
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
        ordering  = ['-created']

    def __str__(self):
        return self.title
    
# class Post(models.Model):
#     author = models.ForeignKey(
#         User,
#         on_delete=models.CASCADE,
#         related_name="posts"
#     )
#     title = models.CharField(max_length=255)
#     content = models.TextField()
#     is_public = models.BooleanField(default=True)
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     categories = models.ManyToManyField("Category", blank=True, related_name="posts")

#     class Meta:
#         ordering = ["-created_at"]

#     def __str__(self):
#         return self.title
    
# class Comment(models.Model):
#     post = models.ForeignKey(
#         Post,
#         on_delete=models.CASCADE,
#         related_name="comments"
#     )
#     user = models.ForeignKey(
#         User,
#         on_delete=models.CASCADE,
#         related_name="comments"
#     )
#     content = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)
#     parent = models.ForeignKey(
#         "self",
#         null=True,
#         blank=True,
#         on_delete=models.CASCADE,
#         related_name="replies"
#     )

#     def __str__(self):
#         return f"Comment by {self.user} on {self.post}"

# class Category(models.Model):
#     name = models.CharField(max_length=30, unique=True)
#     slug = models.SlugField(max_length=50, unique=True)

#     class Meta:
#         verbose_name_plural = "categories"

#     def __str__(self):
#         return self.name
