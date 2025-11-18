from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True, verbose_name="Аватар")
    reputation = models.IntegerField(default=0, verbose_name="Репутация")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Профиль"
        verbose_name_plural = "Профили"

    def __str__(self):
        return self.user.username


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name="Название")

    class Meta:
        verbose_name = "Тег"
        verbose_name_plural = "Теги"

    def __str__(self):
        return self.name


class QuestionManager(models.Manager):
    def new(self):
        return self.order_by('-created_at')

    def hot(self):
        return self.order_by('-votes')

    def by_tag(self, tag_name):
        return self.filter(tags__name=tag_name)


class Question(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name="Заголовок"
    )

    text = models.TextField(
        max_length=5000,
        verbose_name="Текст вопроса"
    )

    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name="Автор"
    )

    tags = models.ManyToManyField(Tag, verbose_name="Теги")
    votes = models.IntegerField(default=0, verbose_name="Голосов")
    answers_count = models.IntegerField(default=0, verbose_name="Количество ответов")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

    objects = QuestionManager()

    class Meta:
        verbose_name = "Вопрос"
        verbose_name_plural = "Вопросы"

    def __str__(self):
        return self.title

    def update_answers_count(self):
        self.answers_count = self.answer_set.count()
        self.save()

    def update_votes(self):
        from .models import QuestionLike
        likes = QuestionLike.objects.filter(question=self)
        self.votes = sum(like.value for like in likes)
        self.save()

    def update_author_reputation(self):
        total_votes = self.votes
        if total_votes > 0:
            reputation_change = total_votes * 5  # +5 за каждый положительный голос
            self.author.profile.reputation += reputation_change
            self.author.profile.save()


class Answer(models.Model):
    text = models.TextField(
        max_length=2000,
        verbose_name="Текст ответа"
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        verbose_name="Вопрос"
    )

    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name="Автор"
    )

    votes = models.IntegerField(default=0, verbose_name="Голосов")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Ответ"
        verbose_name_plural = "Ответы"

    def __str__(self):
        return f"Ответ на: {self.question.title}"

    def update_votes(self):
        from .models import AnswerLike
        likes = AnswerLike.objects.filter(answer=self)
        self.votes = sum(like.value for like in likes)
        self.save()

    def update_author_reputation(self):
        total_votes = self.votes
        if total_votes > 0:
            reputation_change = total_votes * 2
            self.author.profile.reputation += reputation_change
            self.author.profile.save()


class QuestionLike(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name="Пользователь"
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        verbose_name="Вопрос"
    )

    value = models.SmallIntegerField(
        choices=[(1, 'Лайк'), (-1, 'Дизлайк')],
        verbose_name="Оценка"
    )

    class Meta:
        verbose_name = "Лайк вопроса"
        verbose_name_plural = "Лайки вопросов"
        unique_together = ['user', 'question']

    def __str__(self):
        action = "лайкнул" if self.value == 1 else "дизлайкнул"
        return f"{self.user.username} {action} вопрос: {self.question.title}"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.question.update_votes()
        self.question.update_author_reputation()


class AnswerLike(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name="Пользователь"
    )

    answer = models.ForeignKey(
        Answer,
        on_delete=models.CASCADE,
        verbose_name="Ответ"
    )

    value = models.SmallIntegerField(
        choices=[(1, 'Лайк'), (-1, 'Дизлайк')],
        verbose_name="Оценка"
    )

    class Meta:
        verbose_name = "Лайк ответа"
        verbose_name_plural = "Лайки ответов"
        unique_together = ['user', 'answer']

    def __str__(self):
        action = "лайкнул" if self.value == 1 else "дизлайкнул"
        return f"{self.user.username} {action} ответ #{self.answer.id}"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.answer.update_votes()
        self.answer.update_author_reputation()
