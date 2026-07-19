from django.contrib import admin
from .models import Question, Choice, Vote


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3


class QuestionAdmin(admin.ModelAdmin):
    fieldsets = [
        (None, {"fields": ["question_text"]}),
        ("Date information", {"fields": ["pub_date"]}),
    ]
    inlines = [ChoiceInline]


admin.site.register(Question, QuestionAdmin)


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "question",
        "choice",
        "created_at",
    )

    list_filter = (
        "created_at",
        "question",
    )

    search_fields = (
        "user__username",
    )