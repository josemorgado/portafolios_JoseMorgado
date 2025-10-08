from django.urls import path
from .views import render_posts, render_one_post

app_name = "blog"

urlpatterns = [
    path("", render_posts, name="posts"),
    path("post/<int:post_id>", render_one_post, name="one_post")
    # Esta ruta mandara la variable entre <> a la funcion render_one_posts
]
