"""
URL configuration for app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.urls import path
from .views import post_page, add_comment, index
from .models import Post, Comment

urlpatterns = [
    path("", index, name="blog"),
    path("<int:post_id>", post_page, name="post_page"),
    path("add-comment/<int:comment_id>", add_comment, name="add_comment")
]

# class Meta:
#     model = Comment
#     exclude = ['post']
