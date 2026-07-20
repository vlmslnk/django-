from django.urls import path
from . import views


app_name = "polls"


urlpatterns = [

    # Главная
    path(
        "",
        views.home,
        name="home"
    ),


    # Вопросы
    path(
        "questions/",
        views.index,
        name="index"
    ),


    # Авторизация
    path(
        "register/",
        views.register,
        name="register"
    ),


    path(
        "profile/",
        views.profile,
        name="profile"
    ),


    # Админская статистика
    path(
        "statistics/",
        views.statistics,
        name="statistics"
    ),


    # Голосование
    path(
        "<int:question_id>/",
        views.detail,
        name="detail"
    ),


    path(
        "<int:question_id>/results/",
        views.results,
        name="results"
    ),


    path(
        "<int:question_id>/vote/",
        views.vote,
        name="vote"
    ),

]

