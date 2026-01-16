from django.shortcuts import render, get_object_or_404
from .models import Post, Category

def home(request):
    # Get all categories for menu
    categories = Category.objects.all()
    
    # Hero post: Highest views
    hero_post = Post.objects.order_by('-views').first()
    
    # Recent posts (exclude hero post if exists)
    if hero_post:
        recent_posts = Post.objects.exclude(pk=hero_post.pk).order_by('-created_at')[:12]
    else:
        recent_posts = Post.objects.order_by('-created_at')[:12]

    context = {
        'categories': categories,
        'hero_post': hero_post,
        'recent_posts': recent_posts,
    }
    return render(request, 'core/home.html', context)

def post_detail(request, pk):
    categories = Category.objects.all()
    post = get_object_or_404(Post, pk=pk)
    
    # Increment views
    post.views += 1
    post.save()

    context = {
        'categories': categories,
        'post': post,
    }
    return render(request, 'core/post_detail.html', context)

def category_view(request, category_slug):
    categories = Category.objects.all()
    category = get_object_or_404(Category, slug=category_slug)
    posts = Post.objects.filter(category=category).order_by('-created_at')

    context = {
        'categories': categories,
        'current_category': category,
        'posts': posts,
    }
    return render(request, 'core/category.html', context)
