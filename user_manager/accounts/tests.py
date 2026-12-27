from django.contrib.auth.hashers import check_password
from django.contrib.auth.models import User
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse

from .models import Account

DATA = {"name": "Ram", "username": "ram@gmail.com", "raw_password": "Str0ng!Pass99",
        "quota": 500, "domain": "example.com", "isadmin": 0, "active": 1}


class AccountTests(TestCase):
    def setUp(self):
        self.client.force_login(User.objects.create_superuser("boss", "b@example.com", "x"))

    def add(self, **changes):
        return self.client.post(reverse("account_add"), {**DATA, **changes})

    def test_password_is_hashed_and_never_shown(self):
        self.assertEqual(self.add().status_code, 302)
        account = Account.objects.get()
        self.assertNotEqual(account.password, DATA["raw_password"])
        self.assertTrue(check_password(DATA["raw_password"], account.password))
        page = self.client.get(reverse("account_edit", args=[account.pk]))
        self.assertNotContains(page, account.password)

    def test_blank_password_on_edit_keeps_hash(self):
        self.add()
        account = Account.objects.get()
        old = account.password
        self.client.post(reverse("account_edit", args=[account.pk]), {**DATA, "raw_password": "", "quota": 900})
        account.refresh_from_db()
        self.assertEqual((account.password, account.quota), (old, 900))

    def test_bad_input_rejected(self):
        for bad in ({"username": "ram@yahoo.com"}, {"quota": "abc"}, {"quota": -1},
                    {"active": 2}, {"isadmin": 5}, {"raw_password": ""}):
            self.assertEqual(self.add(**bad).status_code, 200, bad)
        self.assertEqual(Account.objects.count(), 0)

    def test_toggle_and_list(self):
        self.add()
        account = Account.objects.get()
        self.client.post(reverse("account_toggle", args=[account.pk]))
        account.refresh_from_db()
        self.assertEqual(account.active, 0)
        self.assertContains(self.client.get(reverse("account_list")), "0 - Passive")

    def test_database_rejects_other_values(self):
        self.add()
        with self.assertRaises(IntegrityError), transaction.atomic():
            Account.objects.update(active=7)

    def test_login_required(self):
        self.client.logout()
        self.assertEqual(self.client.get(reverse("account_list")).status_code, 302)

    def test_admin_pages(self):
        self.add()
        for url in ("/admin/accounts/account/", "/admin/accounts/account/add/",
                    f"/admin/accounts/account/{Account.objects.get().pk}/change/"):
            self.assertEqual(self.client.get(url).status_code, 200, url)
