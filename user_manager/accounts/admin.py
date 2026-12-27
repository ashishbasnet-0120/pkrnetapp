from django.contrib import admin

from .forms import AccountForm
from .models import Account


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    form = AccountForm
    fields = ["name", "username", "raw_password", "quota", "domain", "isadmin", "active"]
    list_display = ["name", "username", "quota", "domain", "isadmin", "active"]
    list_filter = ["active", "isadmin", "domain"]
    search_fields = ["name", "username", "domain"]
