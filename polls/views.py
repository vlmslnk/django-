from django.utils import timezone

from django.shortcuts import (
    get_object_or_404,
    render,
    redirect
)

from django.http import HttpResponseRedirect

from django.urls import reverse

from django.contrib.auth import login

from django.contrib.auth.decorators import login_required

from django.contrib.admin.views.decorators import staff_member_required


from .models import Question, Vote
from .forms import RegistrationForm



# Главная страница

def home(request):

    polls_count = Question.objects.count()

    user_votes = 0

    if request.user.is_authenticated:
        user_votes = Vote.objects.filter(
            user=request.user
        ).count()


    return render(
        request,
        "polls/home.html",
        {
            "polls_count": polls_count,
            "user_votes": user_votes,
        }
    )


# Список вопросов

def index(request):

    latest_question_list = Question.objects.filter(
        pub_date__lte=timezone.now()
    ).order_by("-pub_date")[:5]


    return render(
        request,
        "polls/index.html",
        {
            "latest_question_list": latest_question_list
        }
    )



# Страница голосования

def detail(request, question_id):

    question = get_object_or_404(
        Question.objects.filter(
            pub_date__lte=timezone.now()
        ),
        pk=question_id
    )


    return render(
        request,
        "polls/detail.html",
        {
            "question": question
        }
    )



# Обработка голоса

@login_required
def vote(request, question_id):

    question = get_object_or_404(
        Question,
        pk=question_id
    )


    # проверяем, голосовал ли уже пользователь
    already_voted = Vote.objects.filter(
        user=request.user,
        question=question
    ).exists()


    if already_voted:
        return render(
            request,
            "polls/already_voted.html",
            {
                "question": question
            }
        )


    selected_choice = get_object_or_404(
        question.choice_set,
        pk=request.POST["choice"]
    )


    selected_choice.votes += 1
    selected_choice.save()


    Vote.objects.create(
        user=request.user,
        question=question,
        choice=selected_choice
    )


    return HttpResponseRedirect(
        reverse(
            "polls:results",
            args=(question.id,)
        )
    )



# Результаты

def results(request, question_id):

    question = get_object_or_404(
        Question,
        pk=question_id
    )


    return render(
        request,
        "polls/results.html",
        {
            "question": question
        }
    )



# Регистрация

def register(request):

    if request.method == "POST":

        form = RegistrationForm(
            request.POST
        )


        if form.is_valid():

            user = form.save(
                commit=False
            )


            user.set_password(
                form.cleaned_data["password"]
            )


            user.save()


            login(
                request,
                user
            )


            return redirect(
                "polls:home"
            )


    else:

        form = RegistrationForm()



    return render(
        request,
        "polls/register.html",
        {
            "form": form
        }
    )



# Профиль пользователя

@login_required
def profile(request):

    votes = Vote.objects.filter(
        user=request.user
    ).select_related(
        "question",
        "choice"
    ).order_by(
        "-created_at"
    )


    return render(
        request,
        "polls/profile.html",
        {
            "votes": votes
        }
    )



# Статистика только для админа

@staff_member_required
def statistics(request):

    votes = Vote.objects.select_related(
        "user",
        "question",
        "choice"
    ).order_by(
        "-created_at"
    )


    return render(
        request,
        "polls/statistics.html",
        {
            "votes": votes
        }
    )