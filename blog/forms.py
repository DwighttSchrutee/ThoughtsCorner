from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Post, Comment

# ── Shared widget CSS ─────────────────────────────────────────────────────────

INPUT_CLASS    = (
    'w-full px-4 py-3 border border-gray-200 rounded-xl text-sm '
    'focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent '
    'transition-all placeholder-gray-400'
)
TEXTAREA_CLASS = INPUT_CLASS + ' resize-none'


# ── Post ──────────────────────────────────────────────────────────────────────

class PostForm(forms.ModelForm):
    class Meta:
        model   = Post
        fields  = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={
                'class':       INPUT_CLASS,
                'placeholder': 'Give your thought a title…',
            }),
            'content': forms.Textarea(attrs={
                'class':       TEXTAREA_CLASS,
                'rows':        14,
                'placeholder': 'Write your thoughts here…',
            }),
        }


# ── Comment ───────────────────────────────────────────────────────────────────

class CommentForm(forms.ModelForm):
    class Meta:
        model   = Comment
        fields  = ['content']
        labels  = {'content': ''}          # label hidden; placeholder does the job
        widgets = {
            'content': forms.Textarea(attrs={
                'class':       TEXTAREA_CLASS,
                'rows':        3,
                'placeholder': 'Share your thoughts on this post…',
            }),
        }


# ── Sign Up ───────────────────────────────────────────────────────────────────

class SignUpForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class':       INPUT_CLASS,
            'placeholder': 'you@example.com',
        }),
    )

    class Meta:
        model   = User
        fields  = ['username', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={
                'class':       INPUT_CLASS,
                'placeholder': 'Choose a username',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # UserCreationForm creates password widgets itself; patch them here
        self.fields['password1'].widget.attrs.update({
            'class': INPUT_CLASS, 'placeholder': 'Create a password',
        })
        self.fields['password2'].widget.attrs.update({
            'class': INPUT_CLASS, 'placeholder': 'Confirm your password',
        })
