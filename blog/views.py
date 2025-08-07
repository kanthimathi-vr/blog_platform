from django.shortcuts import render, get_object_or_404
from .models import Post, Category
from django.db.models import Q
from django.core.paginator import Paginator

def blog_list(request):
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')

    posts = Post.objects.all()

    if query:
        posts = posts.filter(Q(title__icontains=query) | Q(content__icontains=query))

    if category:
        posts = posts.filter(category__name=category)

    paginator = Paginator(posts, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()

    return render(request, 'blog/blog_list.html', {
        'posts': page_obj,
        'categories': categories
    })

def blog_detail(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    return render(request, 'blog/blog_detail.html', {'post': post})
