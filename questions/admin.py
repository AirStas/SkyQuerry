from django.contrib import admin
from .models import Profile, Tag, Question, Answer, QuestionLike, AnswerLike


class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 1
    raw_id_fields = ['author', 'question']
    classes = ['collapse']


class QuestionLikeInline(admin.TabularInline):
    model = QuestionLike
    extra = 1
    raw_id_fields = ['user', 'question']
    classes = ['collapse']


class AnswerLikeInline(admin.TabularInline):
    model = AnswerLike
    extra = 1
    raw_id_fields = ['user', 'answer']
    classes = ['collapse']


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'reputation', 'created_at']
    search_fields = ['user__username']
    raw_id_fields = ['user']
    list_filter = ['created_at']


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']
    list_filter = ['name']


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'votes', 'answers_count', 'created_at']
    list_filter = ['created_at', 'tags']
    search_fields = ['title', 'text']
    raw_id_fields = ['author', 'tags']
    inlines = [AnswerInline, QuestionLikeInline]
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ['question', 'author', 'votes', 'created_at']
    list_filter = ['created_at']
    search_fields = ['text', 'question__title']
    raw_id_fields = ['author', 'question']
    inlines = [AnswerLikeInline]
    readonly_fields = ['created_at']


@admin.register(QuestionLike)
class QuestionLikeAdmin(admin.ModelAdmin):
    list_display = ['user', 'question', 'value', 'id']
    list_filter = ['value']
    search_fields = ['user__username', 'question__title']
    raw_id_fields = ['user', 'question']


@admin.register(AnswerLike)
class AnswerLikeAdmin(admin.ModelAdmin):
    list_display = ['user', 'answer', 'value', 'id']
    list_filter = ['value']
    search_fields = ['user__username', 'answer__id']
    raw_id_fields = ['user', 'answer']
