import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "blog_project.settings")
django.setup()

from blog.models import Comment, Post


def main() -> None:
    # Створення постів
    post1 = Post.objects.create(
        title="Перший пост у блозі",
        content="Вітаємо у нашому новому блозі на Django!",
    )
    post2 = Post.objects.create(
        title="Робота з Django ORM",
        content="Django ORM дозволяє зручно працювати з базою даних через Python.",
    )

    # Додавання коментарів до постів
    post1.add_comment(author="Олена", text="Дуже цікавий початок!")
    Comment.objects.create(
        post=post1,
        author="Максим",
        text="Чекаю на нові публікації.",
    )
    post2.add_comment(author="Дмитро", text="ORM значно спрощує розробку.")

    # Редагування посту
    post1.edit(
        title="Перший пост у блозі (оновлено)",
        content="Вітаємо у нашому новому блозі на Django! Статтю оновлено.",
    )

    # Виведення всіх постів та їхніх коментарів
    for post in Post.objects.prefetch_related("comments"):
        print(f"Пост: {post.title} ({post.published_date:%Y-%m-%d %H:%M})")
        print(f"Зміст: {post.content}")
        print("Коментарі:")
        for comment in post.comments.all():
            print(f"  - [{comment.created_at:%Y-%m-%d %H:%M}] {comment.author}: {comment.text}")
        print()


if __name__ == "__main__":
    main()
