from django.db import models
from django.utils import timezone


class Post(models.Model):
    """Blog post model with title, content, and publication date."""

    title = models.CharField(max_length=200)
    content = models.TextField()
    published_date = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-published_date"]

    def __str__(self) -> str:
        return self.title

    def add_comment(self, author: str, text: str) -> "Comment":
        """Create and attach a new comment to this post."""
        return Comment.objects.create(post=self, author=author, text=text)

    def edit(self, title: str | None = None, content: str | None = None) -> None:
        """Update post title and/or content and persist changes."""
        update_fields = []
        if title is not None:
            self.title = title
            update_fields.append("title")
        if content is not None:
            self.content = content
            update_fields.append("content")
        if update_fields:
            self.save(update_fields=update_fields)


class Comment(models.Model):
    """Comment model linked to a blog post."""

    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="comments",
    )
    author = models.CharField(max_length=100)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]

    def __str__(self) -> str:
        return f"{self.author}: {self.text[:30]}"
