from django.urls import path
from blog.routes.post_routes import list_posts, get_post, create_post, update_post, delete_post

urlpatterns = [
    path('posts/', list_posts),
    path('posts/<int:post_id>/', get_post),
    path('posts/', create_post),
    path('posts/<int:post_id>/', update_post),
    path('posts/<int:post_id>/', delete_post),
]
