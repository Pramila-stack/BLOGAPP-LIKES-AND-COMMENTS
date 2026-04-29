

from django import forms

from blog_app.models import Comment, Post

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["content"]

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title','content']

class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username',"email","password1","password2"]