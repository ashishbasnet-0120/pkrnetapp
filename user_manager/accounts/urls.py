from django.urls import path

from . import views

urlpatterns = [
    path("", views.account_list, name="account_list"),
    path("add/", views.account_edit, name="account_add"),
    path("<int:pk>/edit/", views.account_edit, name="account_edit"),
    path("<int:pk>/toggle/", views.account_toggle, name="account_toggle"),
    path("<int:pk>/delete/", views.account_delete, name="account_delete"),
]