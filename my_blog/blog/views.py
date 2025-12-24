from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from .models import Post
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.views import View
from django.urls import reverse
from django.urls import reverse_lazy 
from .models import Post, Tag
from .form import PostForm, PostEditForm

from .form import CommentForm

# Create your views here.
class LandingPageView(ListView):
  model = Post
  template_name = "blog/index.html"
  ordering = ["-date"]
  context_object_name = "posts"

  def get_queryset(self):
    queryset = super().get_queryset()
    data = queryset[:3]
    return data


class AllPostsPage(ListView):
  template_name = "blog/all-posts.html"
  model = Post
  context_object_name = "all_posts"
  ordering = ["-date"]


class SingleBlogPost(View):
  # def is_stored_post(self, request, post_id):
  #       stored_posts = request.session.get("stored_posts")
  #       if stored_posts is not None:
  #         is_saved_for_later = post_id in stored_posts
  #       else:
  #         is_saved_for_later = False

  #       return is_saved_for_later
  
  def get(self, request, slug):
    post = Post.objects.get(slug = slug)

    stored_posts = request.session.get("stored_posts")

    if stored_posts is not None:
        is_saved_for_later = post.id in stored_posts
    else:
        is_saved_for_later = False
    

    context = {
          "post": post,
          "post_tags": post.tags.all(),
          "comment_form": CommentForm(),
          "comments": post.comments.all().order_by("-id"),
          "saved_for_later": is_saved_for_later
        }
    return render(request, "blog/post-detail.html", context)

  def post(self, request, slug):
      comment_form = CommentForm(request.POST)
      post = Post.objects.get(slug=slug)

      if comment_form.is_valid():
        comment = comment_form.save(commit=False)
        comment.post = post
        comment.save()

        return HttpResponseRedirect(reverse("post-detail-page", args=[slug]))

      context = {
        "post": post,
        "post_tags": post.tags.all(),
        "comment_form": comment_form,
        "comments": post.comments.all().order_by("-id")
      }
      return render(request, "blog/post-detail.html", context)


class ReadLaterView(View):
    def get(self, request):
        stored_posts = request.session.get("stored_posts")

        context = {}

        if stored_posts is None or len(stored_posts) == 0:
            context["posts"] = []
            context["has_posts"] = False
        else:
          posts = Post.objects.filter(id__in=stored_posts)
          context["posts"] = posts
          context["has_posts"] = True

        return render(request, "blog/stored-posts.html", context)


    def post(self, request):
        stored_posts = request.session.get("stored_posts")

        if stored_posts is None:
          stored_posts = []

        post_id = int(request.POST["post_id"])

        if post_id not in stored_posts:
          stored_posts.append(post_id)
        else:
          stored_posts.remove(post_id)

        request.session["stored_posts"] = stored_posts
        
        return HttpResponseRedirect("/")
    
class CreatePostView(CreateView):
    model = Post
    form_class = PostForm
    template_name = "blog/create-post.html"
    
    success_url = reverse_lazy("posts-page")

    def form_valid(self, form):
        response = super().form_valid(form)
        
        new_post = self.object 

        new_tags_text = form.cleaned_data.get('new_tags')

        if new_tags_text:
            tag_names = new_tags_text.split(',')

            for name in tag_names:
                name = name.strip()
                
                if name: 
                    tag, created = Tag.objects.get_or_create(caption=name)
                    new_post.tags.add(tag)

        return response
  
class UpdatePostView(UpdateView):
    model = Post
    form_class = PostEditForm
    template_name = "blog/edit_post.html"
    
    def get_success_url(self):
        return reverse("post-detail-page", args=[self.object.slug])
    
class DeletePostView(DeleteView):
    model = Post
    template_name = "blog/delete_post.html"
    
    success_url = reverse_lazy("posts-page")
