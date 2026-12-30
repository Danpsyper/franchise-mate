from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import AbstractUser

from franchise.models import Franchisor, Franchisee, Franchise, Worker


@admin.register(Franchisor)
class FranchisorAdmin(admin.ModelAdmin):
    list_display = ["name", "country"]


@admin.register(Franchise)
class FranchiseAdmin(admin.ModelAdmin):
    list_display = ["location", "franchisor", "franchisee"]

@admin.register(Worker)
class WorkerAdmin(admin.ModelAdmin):
    list_display = ["first_name",
                    "last_name",
                    "email",
                    "phone_number",
                    "position",
                    "franchise"]

@admin.register(Franchisee)
class FranchiseeAdmin(UserAdmin):
    list_display = UserAdmin.list_display + ("phone_number", "company")
    fieldsets = UserAdmin.fieldsets + (
        ("Franchisee info", {"fields": ("phone_number", "company")}),
    )
