from .models import Tag, Profile


def popular_tags(request):
    """Добавляет популярные теги в контекст всех шаблонов"""
    tags = Tag.objects.all()[:8]
    return {'popular_tags': tags}


def best_users(request):
    """Добавляет лучших пользователей в контекст всех шаблонов"""
    best_profiles = Profile.objects.order_by('-reputation')[:4]
    best_users_list = [profile.user for profile in best_profiles]
    return {'best_users': best_users_list}


def site_info(request):
    """Базовая информация о сайте"""
    return {
        'site_name': 'SkyQuerry',
        'site_description': 'Сообщество авиационных специалистов'
    }
