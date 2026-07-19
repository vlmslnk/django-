from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from .models import Question, Choice, Vote
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth import login
from django.contrib.auth.models import User
from .forms import RegistrationForm

def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)

    selected_choice = question.choice_set.get(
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
        reverse("polls:results", args=(question.id,))
    )

def index(request):
    latest_question_list = Question.objects.filter(
        pub_date__lte=timezone.now()
    ).order_by("-pub_date")[:5]

    context = {"latest_question_list": latest_question_list}

    return render(request, "polls/index.html", context)


def detail(request, question_id):
    question = get_object_or_404(
        Question.objects.filter(pub_date__lte=timezone.now()),
        pk=question_id,
    )
    return render(request, "polls/detail.html", {"question": question})

def results(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, "polls/results.html", {"question": question})

    from .models import Vote


def statistics(request):
    votes = Vote.objects.all().order_by("-created_at")

    return render(
        request,
        "polls/statistics.html",
        {
            "votes": votes
        }
    )

def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(
                form.cleaned_data["password"]
            )
            user.save()

            login(request, user)

            return redirect("polls:index")

    else:
        form = RegistrationForm()

    return render(
        request,
        "polls/register.html",
        {
            "form": form
        }
    )