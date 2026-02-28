from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Post, Profile

# -----------------------------
# User Registration Form
# -----------------------------
class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

# -----------------------------
# Post Form
# -----------------------------
class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'image']  # أضفنا image

# -----------------------------
# Profile Form
# -----------------------------
class ProfileForm(forms.ModelForm):
    username = forms.CharField(required=True)  # جديد
    email = forms.EmailField(required=True)

    class Meta:
        model = Profile
        fields = ['image']  # الصورة فقط من Profile

