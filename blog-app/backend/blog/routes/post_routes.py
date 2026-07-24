from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from blog.services.post_service import PostService

@api_view(['GET'])
def list_posts(request):
    posts = PostService.list_all()
    return Response([p.to_dict() for p in posts])

@api_view(['GET'])
def get_post(request, post_id):
    post = PostService.get_by_id(post_id)
    if not post:
        return Response({'error': 'Post not found'}, status=status.HTTP_404_NOT_FOUND)
    return Response(post.to_dict())

@api_view(['POST'])
def create_post(request):
    title = request.data.get('title')
    content = request.data.get('content', '')
    if not title:
        return Response({'error': 'Title is required'}, status=status.HTTP_400_BAD_REQUEST)
    post = PostService.create(title, content)
    return Response(post.to_dict(), status=status.HTTP_201_CREATED)

@api_view(['PUT'])
def update_post(request, post_id):
    post = PostService.update(
        post_id,
        title=request.data.get('title'),
        content=request.data.get('content')
    )
    if not post:
        return Response({'error': 'Post not found'}, status=status.HTTP_404_NOT_FOUND)
    return Response(post.to_dict())

@api_view(['DELETE'])
def delete_post(request, post_id):
    deleted = PostService.delete(post_id)
    if not deleted:
        return Response({'error': 'Post not found'}, status=status.HTTP_404_NOT_FOUND)
    return Response({'message': 'Post deleted'}, status=status.HTTP_200_OK)
