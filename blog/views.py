from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Article, Tag, Comment
from django.http import HttpResponseForbidden, HttpResponse

# Create your views here.
def index(request):
    # 获取所有URL快捷链接
    url_links = [
        {'name': '首页', 'url': reverse('index')},
        {'name': '文章列表', 'url': reverse('article_list')},
        {'name': '管理后台', 'url': '/admin/'},
    ]
    return render(request, "index.html", {'url_links': url_links})

def article_list(request):
    articles = Article.objects.all().order_by('-publish_time')
    return render(request, "article_list.html", {"articles": articles})

def article_detail(request, article_id):
    article = Article.objects.get(id=article_id)
    article.read_count += 1
    article.save()
    comments = article.comment_set.all().order_by('-create_time')
    return render(request, "article_detail.html", {
        "article": article,
        "comments": comments
    })

def insert_article(request):    
    if request.method != 'POST':
        return HttpResponseForbidden('Only POST method is allowed')
    else:
        title = request.POST['title']
        content = request.POST['content']
        tags = request.POST.getlist('tags')
        if not title or not content:
            return HttpResponse('Title and content are required', status=400)
        article = Article.objects.create(title=title, content=content)
        for tag_name in tags:
            tag, created = Tag.objects.get_or_create(name=tag_name)
            article.tags.add(tag)
            article.save()
        return HttpResponse('Article inserted successfully', status=200)

def add_comment(request, article_id):
    if request.method == 'POST':
        article = Article.objects.get(id=article_id)
        if not article:
            return HttpResponse('Article not found', status=404)
        author = request.POST.get('author')
        content = request.POST.get('content')
        if author and content:
            comment = Comment.objects.create(
                article=article,
                author=author,
                content=content
            )
            return redirect('article_detail', article_id=article_id)
        else:
            return HttpResponse('Author and content are required', status=400)
    return HttpResponseForbidden("Only POST requests allowed")
 
def delete_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    if request.method == 'POST':
        article.delete()
        return HttpResponse('Article deleted successfully', status=200)
    else:
        return HttpResponseForbidden("Only POST requests allowed")

def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    article_id = comment.article.id
    comment.delete()
    if request.method != 'POST':
        return redirect('article_detail', article_id=article_id)
    else:
        return HttpResponseForbidden("Only POST requests allowed")
