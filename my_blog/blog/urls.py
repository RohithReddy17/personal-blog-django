from . import views
from django.urls import path

urlpatterns = [
    path('', views.LandingPageView.as_view(), name="landing-page"),
    path("posts/new-post", views.CreatePostView.as_view(), name="create-post"),
    path('posts', views.AllPostsPage.as_view(), name="posts-page"),
    path("posts/<slug:slug>/edit", views.UpdatePostView.as_view(), name="edit-post"),
    path("posts/<slug:slug>/delete", views.DeletePostView.as_view(), name="delete-post"),
    path('posts/<slug:slug>', views.SingleBlogPost.as_view(), name="post-detail-page"),
    path("read-later", views.ReadLaterView.as_view(), name="read-later")
]
