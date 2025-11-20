from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from . import forms
from . import models
from django.contrib.auth.decorators import login_required
from django.views.generic import CreateView, UpdateView, DeleteView, DetailView
from django.utils.decorators import method_decorator
# from django.views.generic.edit import UpdateView

# Create your views here.
@login_required
def add_posts(request):
    if request.method == 'POST':
        post_form  = forms.PostForm(request.POST)
        if post_form.is_valid():
            post_form.instance.author = request.user
            # print(post_form.author)
            post_form.save()         
            return redirect('homepage')
            # # Create post instance but don't save to DB yet
            # post = post_form.save(commit=False)
            # # Set the author to the current user
            # post.author = request.user
            # # Now save to DB
            # post.save()
            # # Save many-to-many relationships (categories)
            # post_form.save_m2m()
            # return redirect('homepage')
    else: 
        post_form = forms.PostForm()
    return render(request, 'add_post.html', {'form': post_form})

#add post using class based view
@method_decorator(login_required, name='dispatch')
class AddPostCreateView(CreateView):
    model = models.Post
    form_class = forms.PostForm
    template_name = 'add_post.html'
    success_url = reverse_lazy('homepage')
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
        

@login_required
def edit_post(request, id):
    post = models.Post.objects.get(pk=id)
    form = forms.PostForm(instance=post)
    if request.method == 'POST':
        form = forms.PostForm(request.POST, instance=post)
        if form.is_valid():
            form.instance.author = request.user
            form.save()
            return redirect('homepage')

    return render(request, 'edit_post.html', {'form': form})


#update post using class based view
@method_decorator(login_required, name='dispatch')
class EditPostView(UpdateView):
    model = models.Post
    form_class = forms.PostForm
    template_name = 'edit_post.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('homepage')
    

@login_required
def delete_post(request, id):
    post = models.Post.objects.get(pk=id)
    post.delete()
    return redirect('profile', username=request.user.username)

@method_decorator(login_required, name='dispatch')
class DeletePostView(DeleteView):
    model = models.Post
    template_name = 'delete.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('homepage')


class DetailsPostView(DetailView):
    model = models.Post
    template_name = 'post_details.html'
    pk_url_kwarg = 'id'

    def post(self, request, *args, **kwargs):
        comment_form = forms.CommentForm(data=self.request.POST)
        post = self.get_object()

        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            new_comment.post = post
            new_comment.save()
            return redirect('details_post', id=post.id)
        return self.get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        post = self.object
        comments = post.comments.all()
        comment_form = forms.CommentForm()
        context["comments"] = comments
        context["comment_form"] = comment_form
        return context
    


    