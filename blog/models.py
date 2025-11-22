from django.db import models
from django.utils.html import format_html # for show images 
from tinymce.models import HTMLField  # for tinymce editer

# Create your models here.

# Category model
class Category(models.Model):
    cat_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=100)
    description = models.TextField()
    url = models.CharField(max_length=100)
    image = models.ImageField('category/')
    add_date = models.DateTimeField(auto_now_add=True,null=True)
    def image_tag(self):
        return format_html('<img src="/media/{}"  style="height:60px;width:60px;border-radius:50%;" />'.format(self.image))

    def __str__(self):
        return self.title

# Post model
class Post(models.Model):
    post_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=100)
    content = HTMLField()
    url = models.CharField(max_length=100)
    cat = models.ForeignKey(Category,on_delete=models.CASCADE)
    image = models.ImageField('post/')
    def image_tag(self):
        return format_html('<img src="/media/{}"  style="height:50px;width:50px;border-radius:50%;" />'.format(self.image))

    def __str__(self):
        return self.title