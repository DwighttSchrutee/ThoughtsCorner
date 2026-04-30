from django.shortcuts        import render, get_object_or_404, redirect
from django.contrib.auth     import login
from django.contrib          import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions  import PermissionDenied
from django.db.models        import Count
from django.contrib.auth.models import User

from .models import Post, Comment, Like
from .forms  import PostForm, CommentForm, SignUpForm


# ── Home — post list ──────────────────────────────────────────────────────────

def home(request):
    """Show all posts newest-first, annotated with like & comment counts."""
    posts = (
        Post.objects
            .select_related('author')
            .annotate(
                like_count    = Count('likes',    distinct=True),
                comment_count = Count('comments', distinct=True),
            )
            .order_by('-created_at')
    )
    return render(request, 'blog/home.html', {'posts': posts})


# ── Post detail ───────────────────────────────────────────────────────────────

def post_detail(request, pk):
    """Full post page. Handles comment submission via POST."""
    post     = get_object_or_404(Post.objects.select_related('author'), pk=pk)
    comments = post.comments.select_related('author').all()

    user_liked = (
        request.user.is_authenticated
        and Like.objects.filter(user=request.user, post=post).exists()
    )

    comment_form = CommentForm()

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect(f'/accounts/login/?next={request.path}')

        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment        = comment_form.save(commit=False)
            comment.post   = post
            comment.author = request.user
            comment.save()
            messages.success(request, 'Comment posted!')
            return redirect('blog:post_detail', pk=pk)

    return render(request, 'blog/post_detail.html', {
        'post':         post,
        'comments':     comments,
        'comment_form': comment_form,
        'user_liked':   user_liked,
        'like_count':   post.likes.count(),
    })


# ── Create post ───────────────────────────────────────────────────────────────

@login_required
def post_create(request):
    """Logged-in user writes a new post. Author is assigned automatically."""
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post        = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Your post is live!')
            return redirect('blog:post_detail', pk=post.pk)
    else:
        form = PostForm()

    return render(request, 'blog/post_form.html', {
        'form':   form,
        'action': 'Create',
    })


# ── Edit post ─────────────────────────────────────────────────────────────────

@login_required
def post_edit(request, pk):
    """Only the original author may edit their post."""
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        raise PermissionDenied

    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated successfully!')
            return redirect('blog:post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)

    return render(request, 'blog/post_form.html', {
        'form':   form,
        'action': 'Edit',
        'post':   post,
    })


# ── Delete post ───────────────────────────────────────────────────────────────

@login_required
def post_delete(request, pk):
    """Only the original author may delete their post."""
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        raise PermissionDenied

    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deleted.')
        return redirect('blog:home')

    return render(request, 'blog/post_confirm_delete.html', {'post': post})


# ── Like / Unlike (toggle) ────────────────────────────────────────────────────

@login_required
def like_post(request, pk):
    """One click = like; second click = unlike. Enforced by unique_together."""
    post = get_object_or_404(Post, pk=pk)
    like, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created:        # already liked → remove it
        like.delete()
    return redirect('blog:post_detail', pk=pk)


# ── Sign Up ───────────────────────────────────────────────────────────────────

def signup_view(request):
    """Custom signup: creates account and logs the user in immediately."""
    if request.user.is_authenticated:
        return redirect('blog:home')

    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Welcome to Thoughts Corner, {user.username}! 🎉")
            return redirect('blog:home')
    else:
        form = SignUpForm()

    return render(request, 'registration/signup.html', {'form': form})


# ── User Profile ──────────────────────────────────────────────────────────────

def profile(request, username):
    """Public profile: shows a user's posts with aggregated stats."""
    profile_user = get_object_or_404(User, username=username)
    posts = (
        Post.objects
            .filter(author=profile_user)
            .annotate(
                like_count    = Count('likes',    distinct=True),
                comment_count = Count('comments', distinct=True),
            )
            .order_by('-created_at')
    )
    # Evaluate once; reuse the cached queryset for the sums below
    posts = list(posts)
    total_likes    = sum(p.like_count    for p in posts)
    total_comments = sum(p.comment_count for p in posts)

    return render(request, 'blog/profile.html', {
        'profile_user':   profile_user,
        'posts':          posts,
        'total_likes':    total_likes,
        'total_comments': total_comments,
    })
