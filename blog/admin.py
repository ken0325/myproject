from django.contrib import admin
from .models import Post, Type

# Register your models here.

# method 1
# admin.site.register(Post)

# method 2
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'type', 'is_published', 'publish_time']
    list_filter = ['is_featured_post', 'publish_time']
    search_fields = ['title', 'body']
    # ordering = ['title']


@admin.register(Type)
class TypeAdmin(admin.ModelAdmin):
        list_display = ['id', 'title']