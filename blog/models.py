from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.urls import reverse


# ── Post ──────────────────────────────────────────────────────────────────────

class Post(models.Model):
    title      = models.CharField(max_length=200)
    content    = models.TextField()
    author     = models.ForeignKey(
                     User,
                     on_delete=models.CASCADE,
                     related_name='posts',
                 )
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering            = ['-created_at']
        verbose_name        = 'Post'
        verbose_name_plural = 'Posts'

    def __str__(self):
        return f"{self.title}  —  by {self.author.username}"

    def get_absolute_url(self):
        return reverse('blog:post_detail', kwargs={'pk': self.pk})


# ── Comment ───────────────────────────────────────────────────────────────────

class Comment(models.Model):
    post       = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author     = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    content    = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering            = ['created_at']   # oldest first inside a post
        verbose_name        = 'Comment'
        verbose_name_plural = 'Comments'

    def __str__(self):
        return f"Comment by {self.author.username} on '{self.post.title}'"


# ── Like ──────────────────────────────────────────────────────────────────────

class Like(models.Model):
    user       = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes')
    post       = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='likes')
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together     = ('user', 'post')  # one like per user per post
        verbose_name        = 'Like'
        verbose_name_plural = 'Likes'

    def __str__(self):
        return f"{self.user.username} liked '{self.post.title}'"
