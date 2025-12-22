from django.urls import include, path, re_path
from django.conf import settings
from django.conf.urls.static import static
from . import views
from django.views.static import serve

urlpatterns = [
    path('', views.home, name='home'),
    path('post/<int:id>/<slug:slug>', views.post, name='post'),
    path('search/', views.search, name='search'),

    path('type/<int:type_id>', views.type, name='type'),
    
    
    path('news-post/', views.posts_new, name='news-post'),

    path('summernote/', include('django_summernote.urls')),
    path('media/<path:path>', serve, {'document_root': settings.MEDIA_ROOT}),  # 用于上传图片文件，也可以上传其他文件word,ppt等。
    path('static/<path:path>', serve, {'document_root': settings.STATIC_ROOT}),  # 用于加载静态文件


] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
