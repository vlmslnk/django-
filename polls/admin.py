from django.contrib import admin
from .models import Question, Choice, Vote


# ===== Варианты ответов внутри вопроса =====

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 2


# ===== Вопросы =====

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):

    fieldsets = [
        (
            "Question",
            {
                "fields": [
                    "question_text"
                ]
            }
        ),

        (
            "Publication",
            {
                "fields": [
                    "pub_date"
                ]
            }
        ),
    ]


    inlines = [
        ChoiceInline
    ]


    list_display = (
        "question_text",
        "pub_date",
    )


    search_fields = (
        "question_text",
    )


    list_filter = (
        "pub_date",
    )


    ordering = (
        "-pub_date",
    )



# ===== Ответы =====

@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):

    list_display = (
        "choice_text",
        "question",
        "votes",
    )


    search_fields = (
        "choice_text",
        "question__question_text",
    )


    list_filter = (
        "question",
    )


    ordering = (
        "-votes",
    )



# ===== Голоса =====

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
        "choice",
    )


    search_fields = (
        "user__username",
        "question__question_text",
        "choice__choice_text",
    )


    ordering = (
        "-created_at",
    )


    readonly_fields = (
        "created_at",
    )