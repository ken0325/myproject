from django.contrib import admin
from django.urls import path, include, re_path

from django.conf import settings
from django.conf.urls.static import static
from . import views



# from django.views.static import serve


urlpatterns = [
    # re_path(r'^media/(?P<path>.*)$', serve,{'document_root':settings.MEDIA_ROOT}),
    # re_path(r'^static/(?P<path>.*)$', serve,{'document_root':settings.STATIC_ROOT}),

    path('admin/', admin.site.urls),

    path('', include('blog.urls')),

    path('posts/', include('blog.urls')),
    path('users/', include('users.urls')),

    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),



] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# handler404 = views.error_404 # settings.py DEBUG = False, ALLOWED_HOSTS = ['127.0.0.1']