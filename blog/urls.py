from django.urls import path, re_path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('post/<int:id>/<slug:slug>', views.post, name='post'),
    path('search/', views.search, name='search'),

    path('type/<int:type_id>', views.type, name='type'),
    
    
    path('news-post/', views.posts_new, name='news-post'),




] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
