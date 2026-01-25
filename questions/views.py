from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from django.db.models import Q
from .models import Question, Answer, Tag, Profile
from .utils import paginate


def index(request):
    questions = Question.objects.new()
    page = paginate(questions, request, per_page=20)
    return render(request, 'index.html', {'page': page})


def question(request, question_id):
    question_obj = get_object_or_404(Question, id=question_id)
    answers = Answer.objects.filter(question=question_obj)
    answers_page = paginate(answers, request, per_page=30)

    return render(request, 'question.html', {
        'question': question_obj,
        'answers_page': answers_page
    })


def tag(request, tag_name):
    questions = Question.objects.by_tag(tag_name)
    page = paginate(questions, request, per_page=20)
    return render(request, 'tag.html', {
        'tag_name': tag_name,
        'page': page
    })


def hot(request):
    questions = Question.objects.hot()
    page = paginate(questions, request, per_page=20)
    return render(request, 'hot.html', {'page': page})


def search(request):
    query = request.GET.get('q', '').strip()

    if query:
        questions = Question.objects.filter(
            Q(title__icontains=query) | Q(text__icontains=query)
        )
    else:
        questions = Question.objects.none()

    page = paginate(questions, request, per_page=20)
    return render(request, 'search.html', {
        'query': query,
        'page': page
    })


def profile(request, username):
    user_obj = get_object_or_404(User, username=username)

    profile_obj = user_obj.profile

    user_questions = Question.objects.filter(author=user_obj)
    page = paginate(user_questions, request, per_page=10)

    questions_count = user_questions.count()
    answers_count = Answer.objects.filter(author=user_obj).count()

    return render(request, 'profile.html', {
        'username': username,
        'profile': profile_obj,
        'page': page,
        'questions_count': questions_count,
        'answers_count': answers_count,
    })


def ask(request):
    return render(request, 'ask.html')


def login(request):
    return render(request, 'login.html')


def signup(request):
    return render(request, 'signup.html')


def bad_request(request, exception):
    return render(request, '400.html', status=400)


def page_not_found(request, exception):
    return render(request, '404.html', status=404)


def server_error(request):
    return render(request, '500.html', status=500)
