from django.urls import path

from . import views

app_name = "home"

urlpatterns = [
    path("", views.index, name="index"),
    path("inline/", views.inline_demo, name="inline_demo"),
    path("separate/", views.separate_demo, name="separate_demo"),
]
