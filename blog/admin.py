from django.contrib import admin
from .models import Post, Comment, Like


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display    = ('title', 'author', 'created_at', 'updated_at')
    list_filter     = ('author', 'created_at')
    search_fields   = ('title', 'content', 'author__username')
    ordering        = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display    = ('author', 'post', 'created_at')
    list_filter     = ('author', 'created_at')
    search_fields   = ('content', 'author__username', 'post__title')
    ordering        = ('-created_at',)
    readonly_fields = ('created_at',)


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display    = ('user', 'post', 'created_at')
    list_filter     = ('created_at',)
    search_fields   = ('user__username', 'post__title')
    readonly_fields = ('created_at',)
