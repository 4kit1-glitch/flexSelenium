from django.urls import path

from form_app import views

urlpatterns = [
    path("", views.index, name="index"),
    path("result/", views.result, name="result"),
]