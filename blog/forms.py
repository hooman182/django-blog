from django import forms
from .models import Comment, Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = "__all__"
        
        def clean(self):
            cleaned_data = super().clean()
            title = cleaned_data.get("title")
            slug  = cleaned_data.get("slug")
            
            if title and not slug:
                from django.utils.text import slugify
                cleaned_data['slug'] = slugify(title)

            return cleaned_data
        
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['name', 'email', 'body']
        labels = {
            'name': ' نام',
            'email': 'ایمیل',
            'body': 'متن'
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'input-field'}),
            'email': forms.EmailInput(attrs={'class': 'input-field'}),
            'body': forms.Textarea(attrs={'class': 'input-field', 'rows': 4}),
        }
