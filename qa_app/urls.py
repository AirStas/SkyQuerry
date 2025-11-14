from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('question/<int:question_id>/', views.question, name='question'),
    path('ask/', views.ask, name='ask'),
    path('login/', views.login, name='login'),
    path('signup/', views.signup, name='signup'),
    path('tag/<str:tag_name>/', views.tag, name='tag'),
    path('profile/<str:username>/', views.profile, name='profile'),
    path('hot/', views.hot, name='hot'),
    path('search/', views.search, name='search'),
]
