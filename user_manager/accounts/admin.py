from django.contrib import admin

from .forms import AccountForm, AliasForm, ForwardingForm
from .models import Account, Alias, Forwarding


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    form = AccountForm
    fields = ["name", "username", "raw_password", "quota", "domain", "department", "isadmin", "active"]
    list_display = ["name", "username", "quota", "domain", "department", "isadmin", "active"]
    list_filter = ["active", "isadmin", "department", "domain"]
    search_fields = ["name", "username", "domain", "department"]


@admin.register(Forwarding)
class ForwardingAdmin(admin.ModelAdmin):
    form = ForwardingForm
    list_display = ["address", "forwarding", "domain", "dest_domain", "is_list", "active"]
    list_filter = ["active", "is_list", "domain", "dest_domain"]
    search_fields = ["address", "forwarding", "domain", "dest_domain"]


@admin.register(Alias)
class AliasAdmin(admin.ModelAdmin):
    form = AliasForm
    list_display = ["address", "department", "domain", "active"]
    list_filter = ["active", "department", "domain"]
    search_fields = ["address", "department", "domain"]