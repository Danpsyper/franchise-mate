from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import generic

from franchise.models import Franchisor, Worker, Franchise, Franchisee


def index(request):
    return render(request, "franchise/index.html", {"name": "world"})


class FranchisorListView(generic.ListView):
    model = Franchisor
    fields = "__all__"
    success_url = reverse_lazy("franchise:franchisor-list")


class FranchiseListView(generic.ListView):
    model = Franchise
    fields = "__all__"
    success_url = reverse_lazy("franchise:franchise-list")

class WorkerListView(generic.ListView):
    model = Worker
    fields = "__all__"
    success_url = reverse_lazy("franchise:worker-list")

class FranchiseeListView(generic.ListView):
    model = Franchisee
    success_url = reverse_lazy("franchise:franchisee-list")

