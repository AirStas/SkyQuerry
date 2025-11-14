from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from qa_app.models import Profile, Tag, Question, Answer, QuestionLike, AnswerLike
import random
from datetime import timedelta
from django.utils import timezone


class Command(BaseCommand):
    help = 'Заполнение БД'

    def add_arguments(self, parser):
        parser.add_argument(
            '--num-questions',
            type=int,
            default=100,
            help='Количество вопросов для создания (по умолчанию: 100)',
        )
        parser.add_argument(
            '--num-users',
            type=int,
            default=10,
            help='Количество пользователей для создания (по умолчанию: 10)',
        )
        parser.add_argument(
            '--num-tags',
            type=int,
            default=15,
            help='Общее количество уникальных тегов (по умолчанию: 15)',
        )
        parser.add_argument(
            '--tags-per-question',
            type=int,
            default=3,
            help='Количество тегов на вопрос (по умолчанию: 3)',
        )
        parser.add_argument(
            '--answers-per-question',
            type=int,
            default=10,
            help='Среднее количество ответов на вопрос (по умолчанию: 10)',
        )
        parser.add_argument(
            '--question-likes',
            type=int,
            default=200,
            help='Количество лайков вопросов (по умолчанию: 200)',
        )
        parser.add_argument(
            '--answer-likes',
            type=int,
            default=200,
            help='Количество лайков ответов (по умолчанию: 200)',
        )

    def handle(self, *args, **options):
        num_questions = options['num_questions']
        num_users = options['num_users']
        num_tags = options['num_tags']
        tags_per_question = options['tags_per_question']
        answers_per_question = options['answers_per_question']
        question_likes_count = options['question_likes']
        answer_likes_count = options['answer_likes']

        self.stdout.write(f'Пользователи: {num_users}, Вопросы: {num_questions}, Теги: {num_tags}')
        self.stdout.write(f'Тегов на ворпрос: {tags_per_question}, Ответов на вопрос: {answers_per_question}')
        self.stdout.write(f'Лайков на вопрос: {question_likes_count}, Лайков на ответ: {answer_likes_count}')

        users = []
        for i in range(num_users):
            username = f'user_{i}'
            email = f'user_{i}@example.com'
            user = User.objects.create_user(
                username=username,
                email=email,
                password='password123'
            )
            profile = user.profile
            profile.reputation = random.randint(0, 1000)
            profile.save()
            users.append(profile)

        self.stdout.write(f'Создано {len(users)} пользователей')

        base_tags = ["авиация", "пилотирование", "аэродинамика", "двигатели",
                     "навигация", "метеорология", "аэропорты", "безопасность"]

        tags = []
        for i in range(min(num_tags, len(base_tags))):
            tag_name = base_tags[i]
            tag = Tag.objects.create(name=tag_name)
            tags.append(tag)

        if num_tags > len(base_tags):
            for i in range(len(base_tags), num_tags):
                base_tag = base_tags[i % len(base_tags)]
                tag_name = f"{base_tag}_{(i // len(base_tags)) + 1}"
                tag = Tag.objects.create(name=tag_name)
                tags.append(tag)

        self.stdout.write(f'Создано {len(tags)} тегов')

        questions = []
        for i in range(num_questions):
            author = random.choice(users)
            days_ago = random.randint(0, 100)
            created_at = timezone.now() - timedelta(days=days_ago)

            lorem_title = f"Вопрос №{i}"
            lorem_text = (
                "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod "
                "tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, "
                "quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. "
                "Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu "
                "fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in "
                "culpa qui officia deserunt mollit anim id est laborum."
            )

            question = Question.objects.create(
                title=lorem_title[:200],
                text=lorem_text[:500],
                author=author,
                votes=random.randint(0, 50),
                created_at=created_at
            )

            question_tags = random.sample(tags, min(tags_per_question, len(tags)))
            question.tags.set(question_tags)
            questions.append(question)

            if (i + 1) % 10 == 0:
                self.stdout.write(f'Создано {i + 1}/{num_questions} вопросов')

        self.stdout.write(f'Создано {len(questions)} вопросов')

        total_answers = num_questions * answers_per_question
        answers = []
        for i in range(total_answers):
            question = random.choice(questions)
            author = random.choice(users)
            days_ago = random.randint(0, 100)
            created_at = timezone.now() - timedelta(days=days_ago)

            lorem_answer = (
                "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod "
                "tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, "
                "quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. "
                "Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu "
                "fugiat nulla pariatur."
            )

            answer = Answer.objects.create(
                text=lorem_answer[:300],
                question=question,
                author=author,
                votes=random.randint(0, 30),
                created_at=created_at
            )
            answers.append(answer)

            if (i + 1) % 100 == 0:
                self.stdout.write(f'Создано {i + 1}/{total_answers} ответов')

        self.stdout.write(f'Создано {len(answers)} ответов')

        for question in questions:
            question.update_answers_count()

        question_likes_created = 0
        for i in range(question_likes_count):
            user_profile = random.choice(users)
            question = random.choice(questions)

            if not QuestionLike.objects.filter(user=user_profile, question=question).exists():
                QuestionLike.objects.create(
                    user=user_profile,
                    question=question,
                    value=random.choice([1, -1])
                )
                question_likes_created += 1

        self.stdout.write(f'Создано {question_likes_created} лайков на вопросы')

        answer_likes_created = 0
        for i in range(answer_likes_count):
            user_profile = random.choice(users)
            answer = random.choice(answers)

            if not AnswerLike.objects.filter(user=user_profile, answer=answer).exists():
                AnswerLike.objects.create(
                    user=user_profile,
                    answer=answer,
                    value=random.choice([1, -1])
                )
                answer_likes_created += 1

        self.stdout.write(f'Создано {answer_likes_created} лайков на ответы')

        self.stdout.write(
            self.style.SUCCESS('База данных заполнена!')
        )
