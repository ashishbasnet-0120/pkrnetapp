from django import forms
from django.contrib.auth.password_validation import validate_password

from .models import Account, Alias, Forwarding


class AccountForm(forms.ModelForm):
    raw_password = forms.CharField(
        label="Password",
        required=False,
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
    )

    class Meta:
        model = Account
        fields = ["name", "username", "raw_password", "quota", "domain", "department", "isadmin", "active"]
        exclude = ["password"]
        widgets = {
            "department": forms.TextInput(attrs={"list": "dept-options", "placeholder": "e.g. IT, HR, Sales"}),
        }

    field_order = ["name", "username", "raw_password", "quota", "domain", "department", "isadmin", "active"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields["raw_password"].help_text = "Leave blank to keep the current password."
        else:
            self.fields["raw_password"].required = True

    def clean_username(self):
        return self.cleaned_data["username"].lower()

    def clean_department(self):
        return self.cleaned_data["department"].strip()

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


class ForwardingForm(forms.ModelForm):
    class Meta:
        model = Forwarding
        fields = ["address", "forwarding", "domain", "dest_domain", "is_list", "active"]

    def clean_address(self):
        return self.cleaned_data["address"].strip().lower()

    def clean_forwarding(self):
        return self.cleaned_data["forwarding"].strip().lower()

    def clean_domain(self):
        return self.cleaned_data["domain"].strip().lower()

    def clean_dest_domain(self):
        return self.cleaned_data["dest_domain"].strip().lower()


class AliasForm(forms.ModelForm):
    class Meta:
        model = Alias
        fields = ["address", "domain", "department", "active"]
        widgets = {
            "department": forms.TextInput(attrs={"list": "dept-options", "placeholder": "e.g. IT, HR, Sales"}),
        }

    def clean_address(self):
        return self.cleaned_data["address"].strip().lower()

    def clean_domain(self):
        return self.cleaned_data["domain"].strip().lower()

    def clean_department(self):
        return self.cleaned_data["department"].strip()