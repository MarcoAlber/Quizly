from django.contrib import admin
from .models import Quiz, Question

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    fields = ("question_title", "question_options", "answer")
    show_change_link = True

@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "created_at", "updated_at")
    list_filter = ("created_at", "updated_at", "user")
    search_fields = ("title", "description", "user__username")
    inlines = [QuestionInline]

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("question_title", "quiz", "created_at", "updated_at")
    list_filter = ("created_at", "updated_at", "quiz")
    search_fields = ("question_title", "quiz__title")
