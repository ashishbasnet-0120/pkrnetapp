from django import forms
from django.contrib.auth.password_validation import validate_password

from .models import Account


class AccountForm(forms.ModelForm):
    # Separate from the model field, so the stored hash is never sent to the browser.
    raw_password = forms.CharField(
        label="Password",
        required=False,
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
    )

    class Meta:
        model = Account
        fields = ["name", "username", "raw_password", "quota", "domain", "isadmin", "active"]
        exclude = ["password"]

    field_order = ["name", "username", "raw_password", "quota", "domain", "isadmin", "active"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields["raw_password"].help_text = "Leave blank to keep the current password."
        else:
            self.fields["raw_password"].required = True

    def clean_username(self):
        return self.cleaned_data["username"].lower()

    def clean_raw_password(self):
        password = self.cleaned_data["raw_password"]
        if password:
            validate_password(password)
        return password

    def save(self, commit=True):
        account = super().save(commit=False)
        if self.cleaned_data["raw_password"]:
            account.set_password(self.cleaned_data["raw_password"])
        if commit:
            account.save()
        return account
