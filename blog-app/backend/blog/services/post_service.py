from blog.models.post_model import Post

class PostService:
    @staticmethod
    def list_all():
        return Post.objects.all().order_by('-created_at')

    @staticmethod
    def get_by_id(post_id):
        try:
            return Post.objects.get(id=post_id)
        except Post.DoesNotExist:
            return None

    @staticmethod
    def create(title, content):
        post = Post(title=title, content=content)
        post.save()
        return post

    @staticmethod
    def update(post_id, title=None, content=None):
        post = PostService.get_by_id(post_id)
        if not post:
            return None
        if title is not None:
            post.title = title
        if content is not None:
            post.content = content
        post.save()
        return post

    @staticmethod
    def delete(post_id):
        post = PostService.get_by_id(post_id)
        if not post:
            return False
        post.delete()
        return True
