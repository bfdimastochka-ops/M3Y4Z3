from django.test import TestCase

from .models import Comment, Post


class BlogORMTests(TestCase):
    def test_create_post_and_add_comments(self) -> None:
        post = Post.objects.create(
            title="Тестовий пост",
            content="Зміст тестового посту",
        )
        comment1 = post.add_comment(author="Іван", text="Перший коментар")
        comment2 = Comment.objects.create(
            post=post,
            author="Марія",
            text="Другий коментар",
        )

        self.assertEqual(post.comments.count(), 2)
        self.assertEqual(list(post.comments.all()), [comment1, comment2])
        self.assertEqual(comment1.author, "Іван")
        self.assertIsNotNone(post.published_date)
        self.assertIsNotNone(comment1.created_at)

    def test_edit_post(self) -> None:
        post = Post.objects.create(
            title="Початкова назва",
            content="Початковий зміст",
        )
        post.edit(title="Оновлена назва", content="Оновлений зміст")
        post.refresh_from_db()

        self.assertEqual(post.title, "Оновлена назва")
        self.assertEqual(post.content, "Оновлений зміст")
