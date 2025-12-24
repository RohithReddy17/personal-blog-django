from django import forms 

from .models import Comment, Post

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        exclude = ["post"]
        labels = {
            'user_name': 'Your Name',
            'user_email': 'Your Email',
            'text': 'Your Comment'
        }

class PostForm(forms.ModelForm):
    new_tags = forms.CharField(
        required=False, 
        label="Create New Tags",
        help_text="Separate multiple tags with commas (e.g. 'Tech, Travel, Life')",
        widget=forms.TextInput(attrs={'placeholder': 'Type new tags here...'})
    )
    class Meta:
        model = Post
        fields = ["title", "image", "content", "tags", "author"] 
        
        labels = {
            "title": "Post Title",
            "image": "Cover Image",
            "tags": "Select Tags",
            "content": "Post Content"
        }

        widgets = {
            "tags": forms.CheckboxSelectMultiple(),
        }

# Add this class below your existing PostForm

class PostEditForm(forms.ModelForm):
    class Meta:
        model = Post
        # ONLY include the 'content' field. 
        # Title, Image, and Tags will remain protected/unchanged.
        fields = ["content"]
        
        labels = {
            "content": "Edit Your Content"
        }


