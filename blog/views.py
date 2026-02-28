from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import CustomUserCreationForm, PostForm, ProfileForm


# -----------------------------
# Home
# -----------------------------
def home(request):
    return render(request, 'home.html')

# -----------------------------
# Register
# -----------------------------
def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})

# -----------------------------
# Login
# -----------------------------
def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

# -----------------------------
# Logout
# -----------------------------
def user_logout(request):
    logout(request)
    return redirect('home')

# -----------------------------
# Profile
# -----------------------------
# blog/views.py

# -----------------------------
# Posts
# -----------------------------
def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'post_list.html', {'posts': posts})



@login_required
def delete_post(request, id):
    post = get_object_or_404(Post, id=id)
    if post.author != request.user:
        return redirect('post_list')
    if request.method == "POST":
        post.delete()
        return redirect('post_list')
    return render(request, 'delete_post.html', {'post': post})

    # blog/views.py


@login_required
def my_posts(request):
    posts = Post.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'my_posts.html', {'posts': posts})


# -----------------------------
# Profile
# -----------------------------
@login_required
def profile(request):
    user = request.user
    if request.method == "POST":
        username = request.POST.get('username', user.username)
        email = request.POST.get('email', user.email)
        user.username = username
        user.email = email

        profile_form = ProfileForm(request.POST, request.FILES, instance=user.profile)
        if profile_form.is_valid():
            profile_form.save()
            user.save()
            return redirect('profile')
    else:
        profile_form = ProfileForm(instance=user.profile)

    return render(request, 'profile.html', {'form': profile_form, 'user': user})

# -----------------------------
# Create/Edit Post
# -----------------------------
@login_required
def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)  # مهم request.FILES
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('post_list')
    else:
        form = PostForm()
    return render(request, 'create_post.html', {'form': form})

@login_required
def edit_post(request, id):
    post = get_object_or_404(Post, id=id)
    if post.author != request.user:
        return redirect('post_list')
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)  # مهم request.FILES
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm(instance=post)
    return render(request, 'create_post.html', {'form': form})

 

def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    return render(request, 'post_detail.html', {'post': post})