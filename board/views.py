from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.template import loader
from django.contrib import messages
from .models import AnonymousPost

# Create your views here.

def index(request):
    """论坛首页，显示所有匿名帖子"""
    posts = AnonymousPost.objects.all()[:20]  # 获取最新的20个帖子
    context = {
        'posts': posts
    }
    return render(request, 'myfirst.html', context)

def create_post(request):
    """创建新的匿名帖子"""
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        content = request.POST.get('content', '').strip()
        
        if title and content:
            # 获取用户IP地址
            x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
            if x_forwarded_for:
                ip = x_forwarded_for.split(',')[0]
            else:
                ip = request.META.get('REMOTE_ADDR')
            
            # 创建新帖子
            AnonymousPost.objects.create(
                title=title,
                content=content,
                ip_address=ip
            )
            messages.success(request, '帖子发布成功！')
        else:
            messages.error(request, '标题和内容不能为空！')
    
    return redirect('board:index')
