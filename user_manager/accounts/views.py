from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import AccountForm, AliasForm, ForwardingForm
from .models import Account, Alias, Forwarding


# --- Accounts ---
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


# --- Forwarding ---
@staff_member_required
def forwarding_list(request):
    return render(request, "accounts/forwarding_list.html", {"forwardings": Forwarding.objects.all()})


@staff_member_required
def forwarding_edit(request, pk=None):
    item = get_object_or_404(Forwarding, pk=pk) if pk else None
    form = ForwardingForm(request.POST or None, instance=item)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Forwarding rule saved.")
        return redirect("forwarding_list")
    return render(request, "accounts/forwarding_form.html", {"form": form, "editing": bool(pk)})


@staff_member_required
@require_POST
def forwarding_toggle(request, pk):
    item = get_object_or_404(Forwarding, pk=pk)
    item.active = 0 if item.active == 1 else 1
    item.save(update_fields=["active"])
    return redirect("forwarding_list")


@staff_member_required
@require_POST
def forwarding_delete(request, pk):
    item = get_object_or_404(Forwarding, pk=pk)
    label = f"{item.address} -> {item.forwarding}"
    item.delete()
    messages.success(request, f"Deleted forwarding {label}.")
    return redirect("forwarding_list")


# --- Aliases ---
@staff_member_required
def alias_list(request):
    aliases = list(Alias.objects.all())
    members_map = {}
    for acc in Account.objects.exclude(department=""):
        key = (acc.department.strip().lower(), acc.domain.strip().lower())
        members_map.setdefault(key, []).append(acc)

    for al in aliases:
        if al.department:
            key = (al.department.strip().lower(), al.domain.strip().lower())
            al.members = members_map.get(key, [])
        else:
            al.members = []

    departments = sorted({al.department for al in aliases if al.department})
    return render(
        request,
        "accounts/alias_list.html",
        {"aliases": aliases, "departments": departments},
    )


@staff_member_required
def alias_edit(request, pk=None):
    item = get_object_or_404(Alias, pk=pk) if pk else None
    form = AliasForm(request.POST or None, instance=item)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Alias saved.")
        return redirect("alias_list")
    return render(request, "accounts/alias_form.html", {"form": form, "editing": bool(pk)})


@staff_member_required
@require_POST
def alias_toggle(request, pk):
    item = get_object_or_404(Alias, pk=pk)
    item.active = 0 if item.active == 1 else 1
    item.save(update_fields=["active"])
    return redirect("alias_list")


@staff_member_required
@require_POST
def alias_delete(request, pk):
    item = get_object_or_404(Alias, pk=pk)
    address = item.address
    item.delete()
    messages.success(request, f"Deleted alias {address}.")
    return redirect("alias_list")