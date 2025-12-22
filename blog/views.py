from datetime import datetime
from django.shortcuts import redirect, render, get_object_or_404

from .models import Post, Type
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required

from .forms import PostForm

DEFUALT_PAGE_NO = 1
RECORD_PER_PAGE = 5

# Create your views here.
def home (request):
    types = Type.objects.all()

    # posts = Post.objects.all()
    posts = Post.objects.filter(publish_time__lt = datetime.now(), is_published = True)
    posts = posts.order_by('publish_time')

    page_no = request.GET.get('page', DEFUALT_PAGE_NO)
    paginator = Paginator(posts, RECORD_PER_PAGE)
    page = paginator.get_page(page_no) # page object

    # data = {'posts': posts}
    data = {'posts': page, 'types':types}
    return render(request, 'index.html', data)

def post (request, id, slug):
    types = Type.objects.all()
    # post = Post.objects.get(id=id, slug=slug)
    post = get_object_or_404(Post, id=id, slug=slug)
    data = {'post': post, 'types':types, 'post_type_id':post.type_id}
    return render(request, 'post.html', data)

def search (request):
    types = Type.objects.all()
    term = request.GET.get('term')

    posts = Post.objects.filter(title__contains = term, publish_time__lt = datetime.now(), is_published = True) |\
            Post.objects.filter(body__contains = term, publish_time__lt = datetime.now(), is_published = True)
    posts = posts.order_by('publish_time')

    page_no = request.GET.get('page', DEFUALT_PAGE_NO)
    paginator = Paginator(posts, RECORD_PER_PAGE)
    page = paginator.get_page(page_no)

    data = {'posts': page, 'term':term, 'types':types}
    return render(request, 'search.html', data)

def type (request, type_id):
    types = Type.objects.all()
    posts = Post.objects.filter(publish_time__lt = datetime.now(), is_published = True, type_id = type_id)
    posts = posts.order_by('publish_time')

    page_no = request.GET.get('page', DEFUALT_PAGE_NO)
    paginator = Paginator(posts, RECORD_PER_PAGE)
    page = paginator.get_page(page_no)

    data = {'types': types, 'posts': page, 'show_menu': True}
    return render(request, 'index.html', data)

@login_required(login_url="/users/login/")
def posts_new (request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)  # Include request.FILES to handle image uploads
        if form.is_valid():
            post = form.save(commit=False)  # Do not save the object yet
            post.user = request.user  # Assign the current user
            post.save()  # Now save the object
            return redirect('../../posts')  # Redirect to a post list or detail view
    else:
        form = PostForm()
    
    return render(request, 'post_new.html', {'form': form})