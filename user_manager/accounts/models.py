from django.contrib.auth.hashers import make_password
from django.core.validators import RegexValidator
from django.db import models

gmail_validator = RegexValidator(
    regex=r"^[A-Za-z0-9._%+-]+@gmail\.com\Z",
    message="Username must be a Gmail address, e.g. name@gmail.com",
)


class Account(models.Model):
    class Flag(models.IntegerChoices):
        NO = 0, "0 - No"
        YES = 1, "1 - Yes"

    class Status(models.IntegerChoices):
        PASSIVE = 0, "0 - Passive"
        ACTIVE = 1, "1 - Active"

    name = models.CharField(max_length=100)
    username = models.EmailField("Username (Gmail)", unique=True, validators=[gmail_validator])
    password = models.CharField(max_length=128)  # holds the hash only
    quota = models.PositiveIntegerField(default=0)
    domain = models.CharField(max_length=255)
    isadmin = models.PositiveSmallIntegerField("Is admin", choices=Flag, default=Flag.NO)
    active = models.PositiveSmallIntegerField(choices=Status, default=Status.ACTIVE)

    class Meta:
        db_table = "accounts"
        ordering = ["id"]
        constraints = [
            models.CheckConstraint(condition=models.Q(isadmin__in=[0, 1]), name="isadmin_0_or_1"),
            models.CheckConstraint(condition=models.Q(active__in=[0, 1]), name="active_0_or_1"),
        ]

    def __str__(self):
        return self.username

    def set_password(self, raw_password):
        self.password = make_password(raw_password)


class Forwarding(models.Model):
    address = models.EmailField(max_length=254)
    forwarding = models.EmailField(max_length=254)
    domain = models.CharField(max_length=255)
    dest_domain = models.CharField("Dest domain", max_length=255)
    is_list = models.BooleanField("Is list", default=False)
    active = models.PositiveSmallIntegerField(choices=Account.Status, default=Account.Status.ACTIVE)

    class Meta:
        db_table = "forwarding"
        ordering = ["id"]
        constraints = [
            models.CheckConstraint(condition=models.Q(active__in=[0, 1]), name="forwarding_active_0_or_1"),
            models.UniqueConstraint(fields=["address", "forwarding"], name="unique_address_forwarding"),
        ]

    def __str__(self):
        return f"{self.address} -> {self.forwarding}"


class Alias(models.Model):
    address = models.EmailField(max_length=254, unique=True)
    domain = models.CharField(max_length=255)
    active = models.PositiveSmallIntegerField(choices=Account.Status, default=Account.Status.ACTIVE)

    class Meta:
        db_table = "alias"
        verbose_name_plural = "Aliases"
        ordering = ["id"]
        constraints = [
            models.CheckConstraint(condition=models.Q(active__in=[0, 1]), name="alias_active_0_or_1"),
        ]

    def __str__(self):
        return self.address