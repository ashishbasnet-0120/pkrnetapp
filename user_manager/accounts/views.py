from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import AccountForm
from .models import Account


@staff_member_required
def account_list(request):
    return render(request, "accounts/list.html", {"accounts": Account.objects.all()})


@staff_member_required
def account_edit(request, pk=None):
    account = get_object_or_404(Account, pk=pk) if pk else None
    form = AccountForm(request.POST or None, instance=account)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Account saved.")
        return redirect("account_list")
    return render(request, "accounts/form.html", {"form": form, "editing": bool(pk)})


@staff_member_required
@require_POST
def account_toggle(request, pk):
    account = get_object_or_404(Account, pk=pk)
    account.active = 0 if account.active == 1 else 1
    account.save(update_fields=["active"])
    return redirect("account_list")

@staff_member_required
@require_POST
def account_delete(request, pk):
    account = get_object_or_404(Account, pk=pk)
    username = account.username
    account.delete()
    messages.success(request, f"Deleted account {username}.")
    return redirect("account_list")