from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()

POST_TEXT_PREVIEW_LENGTH = 15
COMMENT_TEXT_PREVIEW_LENGTH = 20


class Group(models.Model):
    """Модель сообщества для группировки публикаций."""

    title = models.CharField('название', max_length=200)
    slug = models.SlugField('слаг', unique=True)
    description = models.TextField('описание')

    class Meta:
        verbose_name = 'сообщество'
        verbose_name_plural = 'сообщества'

    def __str__(self):
        return self.title


class Post(models.Model):
    """Модель публикации пользователя."""

    text = models.TextField('текст')
    pub_date = models.DateTimeField('дата публикации', auto_now_add=True)
    author = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='posts',
        verbose_name='автор'
    )
    group = models.ForeignKey(
        Group, on_delete=models.SET_NULL,
        related_name='posts', blank=True,
        null=True, verbose_name='сообщество'
    )
    image = models.ImageField(
        'изображение', upload_to='posts/',
        null=True, blank=True
    )

    class Meta:
        ordering = ('-pub_date',)
        verbose_name = 'публикация'
        verbose_name_plural = 'публикации'

    def __str__(self):
        return self.text[:POST_TEXT_PREVIEW_LENGTH]


class Comment(models.Model):
    """Модель комментария к публикации."""

    author = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='comments',
        verbose_name='автор'
    )
    post = models.ForeignKey(
        Post, on_delete=models.CASCADE, related_name='comments',
        verbose_name='публикация'
    )
    text = models.TextField('текст')
    created = models.DateTimeField(
        'дата добавления', auto_now_add=True, db_index=True
    )

    class Meta:
        verbose_name = 'комментарий'
        verbose_name_plural = 'комментарии'
        ordering = ('created',)

    def __str__(self):
        return self.text[:COMMENT_TEXT_PREVIEW_LENGTH]


class Follow(models.Model):
    """Модель подписки пользователя на автора."""

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='subscriptions',
        verbose_name='подписчик'
    )
    following = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='followers',
        verbose_name='автор',
    )

    class Meta:
        verbose_name = 'подписка'
        verbose_name_plural = 'подписки'
        constraints = [
            models.UniqueConstraint(
                fields=('user', 'following'),
                name='unique_follow'
            ),
            models.CheckConstraint(
                condition=~models.Q(user=models.F('following')),
                name='prevent_self_follow',
            ),
        ]

    def __str__(self):
        return f'{self.user.username} подписан на {self.following.username}'
