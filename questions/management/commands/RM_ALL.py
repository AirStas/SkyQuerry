from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.db import transaction
from questions.models import Profile, Tag, Question, Answer, QuestionLike, AnswerLike


class Command(BaseCommand):
    help = 'Полностью очищает базу данных, сохраняя только суперпользователей'

    def handle(self, *args, **options):
        with transaction.atomic():
            AnswerLike.objects.all().delete()
            QuestionLike.objects.all().delete()
            Answer.objects.all().delete()
            Question.objects.all().delete()
            Tag.objects.all().delete()
            Profile.objects.exclude(user__is_superuser=True).delete()
            User.objects.filter(is_superuser=False).delete()

        self.stdout.write('База данных очищена!')
