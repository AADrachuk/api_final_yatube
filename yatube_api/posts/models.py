from django.contrib.auth import get_user_model  # type: ignore
from django.db import models  # type: ignore

from posts.constants import (
    TEXT_SHORT,
    TITLE_MAX_CHAR_LENGTH,
    TITLE_SHORT_CHAR_LENGTH,
    SLUG_MAX_CHAR_LENGTH,
)


User = get_user_model()


class Group(models.Model):
    title = models.CharField(max_length=TITLE_MAX_CHAR_LENGTH)
    slug = models.SlugField(max_length=SLUG_MAX_CHAR_LENGTH, unique=True)
    description = models.TextField()

    class Meta:
        default_related_name = 'groups'
        ordering = ('title',)

    def __str__(self):
        return self.title[:TITLE_SHORT_CHAR_LENGTH]


class Post(models.Model):
    text = models.TextField()
    pub_date = models.DateTimeField(
        'Дата публикации',
        auto_now_add=True,
        db_index=True,
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
    )
    image = models.ImageField(
        upload_to='posts/',
        null=True,
        blank=True
    )
    group = models.ForeignKey(
        Group,
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        verbose_name='Сообщество',
    )

    class Meta:
        default_related_name = 'posts'
        ordering = ('-pub_date',)

    def __str__(self):
        return self.text[:TITLE_SHORT_CHAR_LENGTH]


class Comment(models.Model):
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
    )
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
    )
    text = models.TextField()
    created = models.DateTimeField(
        'Дата добавления',
        auto_now_add=True,
        db_index=True,
    )

    class Meta:
        default_related_name = 'comments'
        ordering = ('created',)

    def __str__(self):
        return (
            f'{self.author}: {self.text[:TEXT_SHORT]} (к посту "{self.post}")'
        )


class Follow(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='follower',
        verbose_name='подписчик',
    )
    following = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='following',
        verbose_name='автор подписки',
    )

    class Meta:
        verbose_name = 'Подписка',
        verbose_name_plural = 'Подписки',
        default_related_name = 'follower'
        constraints = (
            models.UniqueConstraint(
                fields=('user', 'following'),
                name='unique_follow',
            ),
        )

    def __str__(self):
        return f'{self.user} подписан на {self.following}'
