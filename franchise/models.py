from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class Franchisor(models.Model):
    name = models.CharField(max_length=200, unique=True)
    country = models.CharField(max_length=200)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Franchise(models.Model):
    location = models.CharField(max_length=200)
    franchisor = models.ForeignKey(
        Franchisor, on_delete=models.CASCADE, related_name="franchises"
    )
    franchisee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="franchisees",
    )


    class Meta:
        ordering = ["location"]

    def __str__(self):
        return self.location


class Worker(models.Model):
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone_number = models.CharField(max_length=200)
    position = models.CharField(max_length=200)
    franchise = models.ForeignKey(
        Franchise, on_delete=models.CASCADE, related_name="workers"
    )

    class Meta:
        ordering = ["first_name", "last_name"]

    def __str__(self):
        return self.first_name + " " + self.last_name



class Franchisee(AbstractUser):
    phone_number = models.CharField(max_length=200, blank=True)
    company = models.CharField(max_length=200, blank=True)

    class Meta(AbstractUser.Meta):
        verbose_name = "franchisee"
        verbose_name_plural = "franchisees"
        ordering = ["first_name", "last_name", "company"]

    def __str__(self):
        return self.first_name + " " + self.last_name

