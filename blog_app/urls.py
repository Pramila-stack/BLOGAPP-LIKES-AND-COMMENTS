from django.urls import path

from blog_app import views

urlpatterns = [
    path("",views.PostListView.as_view(),name="post-list"),
    path("signup/",views.SignupView.as_view(),name="signup"),
    path("post-detail/<int:pk>/",views.PostDetailView.as_view(),name="post-detail"),
    path("like-post/<int:pk>/",views.LikePostView.as_view(),name="like-post"),
    path('create-post/',views.PostCreateView.as_view(),name="create-post"),
    path("update-post/<int:pk>/",views.PostUpdateView.as_view(),name="update-post"),
    path("delete-post/<int:pk>/",views.PostDeleteView.as_view(),name="delete-post")
]