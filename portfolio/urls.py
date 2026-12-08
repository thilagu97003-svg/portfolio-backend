from django.urls import path

from . import views
from .ask import AskView
from .jd_match import JDMatchView

urlpatterns = [
    path("profile/", views.ProfileView.as_view()),
    path("projects/", views.ProjectList.as_view()),
    path("skills/", views.SkillList.as_view()),
    path("journey/", views.JourneyList.as_view()),
    path("contact/", views.ContactCreate.as_view()),
    path("ask/", AskView.as_view()),
    path("jd-match/", JDMatchView.as_view()),
]
