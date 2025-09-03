from django.contrib import admin
from .models import Post, Comment

# Register your models here.

class Admin(admin.ModelAdmin):
    list_display  = ['title', 'author', 'pub_date']
    fields = ['title', 'pub_date', 'author', 'post']
admin.site.register(Post)

admin.site.register(Comment)


