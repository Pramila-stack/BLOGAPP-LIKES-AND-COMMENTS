from django.shortcuts import render,get_object_or_404,redirect

from django.urls import reverse, reverse_lazy
from django.views.generic import ListView,DetailView,View,CreateView,UpdateView,DeleteView

from blog_app.forms import CommentForm, PostForm, SignupForm
from blog_app.models import Post
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import login

# Create your views here.

class SignupView(CreateView):
    template_name = "registration/signup.html"
    form_class = SignupForm
    success_url = reverse_lazy("post-list")

    def form_valid(self, form):
        user = form.save()
        login(self.request,user)
        return super().form_valid(form)

class PostListView(ListView):
    model = Post
    template_name = "post_list.html"
    context_object_name = "posts"

    def get_queryset(self):
        return Post.objects.all().order_by("-created_at")
    
class PostDetailView(LoginRequiredMixin,DetailView):
    model = Post
    template_name = "post_detail.html"
    context_object_name = "post"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        post = self.get_object()
        context['comments'] = post.comments.all()
        context['comment_form'] = CommentForm()
        return context
    
    def post(self,request,*args,**kwargs):
        post = self.get_object()
        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = self.request.user
            comment.post = post
            comment.save()
            return redirect("post-detail",pk=post.pk)

class LikePostView(LoginRequiredMixin,View):
    def post(self,request,pk):
        post = get_object_or_404(Post,pk=pk)
        user = self.request.user
        if user in post.likes.all():
            post.likes.remove(user)
        else:
            post.likes.add(user)

        return redirect("post-detail",pk=pk)
    
class PostCreateView(LoginRequiredMixin,CreateView):
    model = Post
    template_name = "create_post.html"
    form_class = PostForm
    success_url = reverse_lazy("post-list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.save()
        return super().form_valid(form)
    
class PostUpdateView(LoginRequiredMixin,UpdateView):
    model = Post
    template_name = "create_post.html"
    form_class = PostForm
    
    def get_success_url(self):
        return reverse("post-detail",kwargs={"pk":self.object.pk})

class PostDeleteView(LoginRequiredMixin,DeleteView):
    model = Post
    template_name = "delete_post.html"
    context_object_name = "post"
    success_url = reverse_lazy("post-list")

# class PostDeleteView(LoginRequiredMixin,View):
#     def get(self,request,pk):
#         post = get_object_or_404(Post,pk=pk)
#         post.delete()
#         return redirect("post-list")






        
