"""
URL configuration for pythonProject3 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.conf import settings
from django.urls import path, include
from questions import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('questions.urls')),
]

# Тестовые маршруты для ошибок
if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [path('__debug__/', include(debug_toolbar.urls))] + urlpatterns
    urlpatterns += [
        path('test/400/', views.bad_request, kwargs={'exception': Exception("Test 400")}),
        path('test/404/', views.page_not_found, kwargs={'exception': Exception("Test 404")}),
        path('test/500/', views.server_error),
    ]

handler400 = 'questions.views.bad_request'
handler404 = 'questions.views.page_not_found'
handler500 = 'questions.views.server_error'
