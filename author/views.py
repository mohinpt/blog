from django.shortcuts import render, redirect
from . import forms
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm
from django.contrib.auth import authenticate, login, update_session_auth_hash, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from posts.models import Post
from django.contrib.auth.models import User
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy

# Create your views here.
# def add_author(request):
#     if request.method == 'POST':
#         author_form  = forms.AuthorForm(request.POST)
#         if author_form.is_valid():
#             author_form.save()
#             return redirect('add_author')
#     else: 
#         author_form = forms.AuthorForm()
#     return render(request, 'add_author.html', {'form': author_form})

def register(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            register_form  = forms.RegistationForm(request.POST)
            if register_form.is_valid():
                register_form.save()
                messages.success(request, 'Account created Successfully')
                return redirect('register')
        else: 
            register_form = forms.RegistationForm()
        return render(request, 'register.html', {'form': register_form, 'type': 'Register'})
    else:
        return redirect('profile', username=request.user.username)


def user_login(request):
    if not request.user.is_authenticated:
        if request.method == "POST":
            form = AuthenticationForm(request, request.POST)
            if form.is_valid():
                user_name = form.cleaned_data['username']
                user_pass = form.cleaned_data['password']
                user = authenticate(username=user_name, password=user_pass)
                if user is not None:
                    messages.success(request, 'Login Successfully')
                    login(request, user)
                    return redirect('profile', username=request.user.username)
                else:
                    messages.error(request, 'Invalid username or password.')
            # else:
            #     messages.error(request, 'Invalid form submission.')
        else:
            form = AuthenticationForm()
        return render(request, 'register.html', {'form': form, 'type': 'Login'})
    else:
        return redirect('profile', username=request.user.username)

#user login using class based view
class UserLoginView(LoginView):
    template_name = 'register.html'

    def form_valid(self, form):
        messages.success(self.request, "Login successful")
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.success(self.request, "Invalid credentials")
        return super().form_invalid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["type"] = 'Login'
        return context
    
    def get_success_url(self):
        return reverse_lazy('profile', kwargs={'username': self.request.user.username})
    

def user_logout(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('user_login') 

class UserLogoutView(LogoutView):
    next_page = reverse_lazy('homepage')  # redirect after logout
    http_method_names = ['get', 'post']    # allow GET requests

@login_required
def profile(request, username):
    if request.method == 'POST':
            profile_form  = forms.changeUserData(request.POST, instance=request.user)
            if profile_form.is_valid():
                profile_form.save()
                messages.success(request, 'Account data updated Successfully')
                return redirect('profile', username=request.user.username)
    else: 
        profile_form = forms.changeUserData(instance=request.user)
        # return render(request, 'profile.html', {'form': profile_form})

        # Get all posts by the current logged-in user
        # user_posts = Post.objects.filter(author=request.user)

        # return render(request, 'profile.html', {
        #     'form': profile_form,
        #     'posts': user_posts
        # })

        user = User.objects.get(username=username)
        posts = Post.objects.filter(author=user)

        return render(request, 'profile.html', {
            'form': profile_form,
            'user': user,
            'posts': posts
        })

def pass_change(request):
    if request.method == 'POST':
            form  = PasswordChangeForm(request.user, data=request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, 'Account password change Successfully')
                update_session_auth_hash(request, form.user)
                return redirect('profile', username=request.user.username)
    else: 
        form = PasswordChangeForm(user=request.user)
    return render(request, 'pass_change.html', {'form': form})

