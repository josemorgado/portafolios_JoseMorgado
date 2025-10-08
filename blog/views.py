from django.shortcuts import render, get_object_or_404
from .models import Post
# Create your views here.


def render_posts(request):
    posts = Post.objects.all()
    return render(request, "posts.html", {"posts": posts})


def render_one_post(request, post_id):
    # Esta funcion recibe la variable con el mismo nombre que 
    # hay en la ruta cuando le ponemos /post/<int:post_id>
    post = get_object_or_404(Post, pk=post_id)
    # Esta funcion busca el post con el id que le mandamos
    # si no lo encuentra manda un error 404
    return render(request, "one_post.html", {"post": post})
