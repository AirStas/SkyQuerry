from django.shortcuts import render
from django.utils import timezone
from datetime import timedelta
import random
from .utils import paginate


AVAILABLE_TAGS = [
    'авиация', 'пилотирование', 'аэродинамика', 'двигатели',
    'навигация', 'метеорология', 'аэропорты', 'безопасность'
]

QUESTION_TITLES = [
    "Как правильно выполнять предполетный осмотр самолета?",
    "Проблемы с центровкой Boeing 737",
    "Лучшие практики для посадки в сложных метеоусловиях",
    "Обзор систем автопилота в современных авиалайнерах",
    "Техническое обслуживание Boeing 777",
    "Процедура экстренной посадки на воду",
    "Рекомендации по выбору летной школы",
    "Особенности ночных полетов",
    "Работа с авиационной метеорологией",
    "Оптимизация расхода топлива",
    "Управление воздушным судном в турбулентности",
    "Особенности полетов в горной местности",
    "Современные системы навигации",
    "Борьба с обледенением крыльев",
    "Особенности международных полетов"
]

QUESTION_TEXTS = [
    "Ищу подробное руководство по предполетному осмотру для начинающих пилотов.",
    "Столкнулся с проблемами при расчете центровки с нестандартной загрузкой.",
    "Какие техники и рекомендации существуют для безопасной посадки?",
    "Сравнение различных систем и их особенности использования.",
    "Каковы основные интервалы технического обслуживания?",
    "Какие существуют протоколы и рекомендации для выполнения?",
    "На что обращать внимание при выборе? Какие документы должны быть?",
    "Какие особенности и ограничения существуют?",
    "Как правильно интерпретировать метеоданные перед полетом?",
    "Какие методы позволяют уменьшить расход авиатоплива?",
    "Как правильно действовать при попадании в зону турбулентности?",
    "Какие особенности пилотирования в условиях высокогорья?",
    "Обзор современных навигационных систем и их сравнение.",
    "Эффективные методы предотвращения и борьбы с обледенением.",
    "Особенности подготовки и выполнения международных рейсов."
]


def generate_random_question(question_id):
    """Генерирует случайный вопрос"""
    title = random.choice(QUESTION_TITLES) + f" #{question_id}"
    text = random.choice(QUESTION_TEXTS) + f" Это вопрос номер {question_id}."
    
    num_tags = random.randint(1, 3)
    tags = random.sample(AVAILABLE_TAGS, num_tags)
    
    return {
        'id': question_id,
        'title': title,
        'text': text,
        'votes': random.randint(0, 100),
        'answers_count': random.randint(0, 25),
        'created_at': timezone.now() - timedelta(days=random.randint(0, 365)),
        'tags': [{'name': tag} for tag in tags]
    }


def index(request):
    """Главная страница - новые вопросы (заглушки)"""
    questions = []
    for i in range(1, 101):
        questions.append(generate_random_question(i))
    
    questions.sort(key=lambda x: x['created_at'], reverse=True)
    
    page = paginate(questions, request, per_page=20)
    return render(request, 'index.html', {'page': page})


def question(request, question_id):
    """Страница вопроса с ответами (заглушки)"""
    question_obj = generate_random_question(question_id)
    
    answers = []
    for i in range(1, random.randint(3, 15)):
        answers.append({
            'id': i,
            'text': f'Это ответ #{i} на вопрос. Подробное объяснение с профессиональной точки зрения. Опытные пилоты рекомендуют обратить внимание на несколько ключевых аспектов.',
            'votes': random.randint(0, 30),
            'created_at': timezone.now() - timedelta(hours=random.randint(1, 48)),
            'author': {'user': {'username': f'user_{random.randint(1, 50)}'}}
        })
    
    answers_page = paginate(answers, request, per_page=10)
    return render(request, 'question.html', {
        'question': question_obj,
        'answers_page': answers_page
    })


def tag(request, tag_name):
    """Вопросы по тегу (заглушки)"""
    questions = []
    for i in range(1, 76):
        question_data = generate_random_question(i)

        if tag_name not in [tag['name'] for tag in question_data['tags']]:
            question_data['tags'].append({'name': tag_name})
        questions.append(question_data)
    
    page = paginate(questions, request, per_page=20)
    return render(request, 'tag.html', {
        'tag_name': tag_name,
        'page': page
    })


def hot(request):
    """Популярные вопросы (заглушки)"""
    questions = []
    for i in range(1, 101):
        question_data = generate_random_question(i)

        question_data['votes'] = random.randint(30, 150)
        question_data['answers_count'] = random.randint(10, 40)
        questions.append(question_data)
    
    questions.sort(key=lambda x: x['votes'], reverse=True)
    
    page = paginate(questions, request, per_page=20)
    return render(request, 'hot.html', {'page': page})


def search(request):
    """Поиск (заглушки)"""
    query = request.GET.get('q', '').strip()
    
    questions = []
    if query:
        for i in range(1, random.randint(5, 25)):
            question_data = generate_random_question(i)
            questions.append(question_data)
    
    page = paginate(questions, request, per_page=20)
    return render(request, 'search.html', {
        'query': query,
        'page': page
    })


def profile(request, username):
    """Профиль пользователя (заглушки)"""
    profile_obj = {
        'reputation': random.randint(100, 5000)
    }
    
    questions = []
    for i in range(1, random.randint(5, 20)):
        question_data = generate_random_question(i)
        questions.append(question_data)
    
    page = paginate(questions, request, per_page=10)
    return render(request, 'profile.html', {
        'username': username,
        'profile': profile_obj,
        'page': page,
        'questions_count': len(questions),
        'answers_count': random.randint(10, 50),
    })


def ask(request):
    """Форма вопроса (просто отображение)"""
    return render(request, 'ask.html')


def login(request):
    """Форма входа (просто отображение)"""
    return render(request, 'login.html')


def signup(request):
    """Форма регистрации (просто отображение)"""
    return render(request, 'signup.html')
