from django.db import models

# Create your models here.

class Post(models.Model):
    objects = None
    post = models.TextField()
    title = models.TextField()
    author = models.CharField(max_length=50)
    pub_date = models.DateTimeField()

class Comment(models.Model):
    author = models.CharField(max_length=50)

    text = models.TextField()
    post = models.ForeignKey(Post, on_delete=models.CASCADE)

    def __unicode__(self):
        return (self.post, self.text)
