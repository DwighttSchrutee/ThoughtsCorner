from django.urls import path
from . import views

app_name = 'blog'   # enables {% url 'blog:home' %} etc.

urlpatterns = [
    # Home
    path('',                        views.home,         name='home'),

    # Post CRUD
    path('post/create/',            views.post_create,  name='post_create'),
    path('post/<int:pk>/',          views.post_detail,  name='post_detail'),
    path('post/<int:pk>/edit/',     views.post_edit,    name='post_edit'),
    path('post/<int:pk>/delete/',   views.post_delete,  name='post_delete'),

    # Like toggle (POST only; redirects back to detail)
    path('post/<int:pk>/like/',     views.like_post,    name='like_post'),

    # Auth
    path('signup/',                 views.signup_view,  name='signup'),

    # Profile
    path('profile/<str:username>/', views.profile,      name='profile'),
]
