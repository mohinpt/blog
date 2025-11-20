from django.shortcuts import render
from posts.models import Post
from category.models import Category

def home(request, category_slug = None):
    data = Post.objects.all()
    if category_slug and category_slug != "None":
        try:
            category = Category.objects.get(slug=category_slug)
            data = Post.objects.filter(category=category)
        except Category.DoesNotExist:
            data = Post.objects.none()  # optional: show no posts if category not found
    categories = Category.objects.all()
    return render(request, 'home.html', {"posts": data,  "categories": categories})