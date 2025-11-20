from django import forms
from .models import Post, Comments

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        exclude = ['author']
        # fields = '__all__'
        # fields = ['name', 'bio']
        # exclude = ['bio']

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comments
        fields = ['name', 'email', 'body']