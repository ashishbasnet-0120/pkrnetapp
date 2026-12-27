from django.urls import path

from . import views

urlpatterns = [
    # Accounts
    path("", views.account_list, name="account_list"),
    path("add/", views.account_edit, name="account_add"),
    path("<int:pk>/edit/", views.account_edit, name="account_edit"),
    path("<int:pk>/toggle/", views.account_toggle, name="account_toggle"),
    path("<int:pk>/delete/", views.account_delete, name="account_delete"),
    # Forwarding
    path("forwarding/", views.forwarding_list, name="forwarding_list"),
    path("forwarding/add/", views.forwarding_edit, name="forwarding_add"),
    path("forwarding/<int:pk>/edit/", views.forwarding_edit, name="forwarding_edit"),
    path("forwarding/<int:pk>/toggle/", views.forwarding_toggle, name="forwarding_toggle"),
    path("forwarding/<int:pk>/delete/", views.forwarding_delete, name="forwarding_delete"),
    # Aliases
    path("aliases/", views.alias_list, name="alias_list"),
    path("aliases/add/", views.alias_edit, name="alias_add"),
    path("aliases/<int:pk>/edit/", views.alias_edit, name="alias_edit"),
    path("aliases/<int:pk>/toggle/", views.alias_toggle, name="alias_toggle"),
    path("aliases/<int:pk>/delete/", views.alias_delete, name="alias_delete"),
]