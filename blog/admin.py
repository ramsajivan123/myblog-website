from django.contrib import admin
from .models import Category, Post

#for configration of category admin
class CategoryAdmin(admin.ModelAdmin):
    list_display =('title','description','url','add_date','image_tag')
    search_fields = ('title',)
    
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'content', 'url', 'cat', 'image_tag')
    search_fields = ('title',)
    list_filter = ('cat',)
    list_per_page = 50

# Register your models here.
admin.site.register(Category,CategoryAdmin)
admin.site.register(Post,PostAdmin)