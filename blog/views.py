from django.core.paginator import Paginator
from django.http import HttpResponse
from django.shortcuts import render
from django.template import loader, Context
from django.core.paginator import Paginator, EmptyPage, InvalidPage

from .models import Post, Comment
import csrf

# Create your views here.

def index(request):
    post_list = Post.objects.all().order_by("-pub_date")
    paginator = Paginator(post_list,3)
    try:
        list_page = request.GET.get("list_page",'1')
    except ValueError:
        list_page = 1

    template = loader.get_template('blog/index.html')

    try:
        post_list = paginator.page(list_page)
    except EmptyPage:
        # If page is out of range, deliver last page of results
        post_list = paginator.page(paginator.num_pages)
    except InvalidPage:
        # If page is invalid, deliver the first page of results
        post_list = paginator.page(1)

    context = {'post_list': post_list}
    return HttpResponse(template.render(context))


def post_page(request, post_id):
    post = Post.objects.get(pk=post_id)
    context = {'post':post}
    template = loader.get_template('blog/post.html')
    return HttpResponse(template.render(context))


def add_comment(request, comment_id):
    post = request.POST
    if post.has_key('text') and post['text']:
        comment = Comment(text=post['text'], post=post)
        comment.save()
    template = loader.get_template('blog/comment.html')
    return True