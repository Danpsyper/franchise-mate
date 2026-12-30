from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import generic

from franchise.models import Franchisor, Worker, Franchise, Franchisee


def index(request):
    num_franchisees = Franchisee.objects.count()
    num_franchises = Franchise.objects.count()
    num_franchisors = Franchisor.objects.count()
    num_workers = Worker.objects.count()

    num_visits = request.session.get("num_visits", 0)
    request.session["num_visits"] = num_visits + 1

    context = {
        "num_franchisees": num_franchisees,
        "num_franchises": num_franchises,
        "num_franchisors": num_franchisors,
        "num_workers": num_workers,
        "num_visits": num_visits + 1,
    }

    return render(request, "franchise/index.html", context=context)


class FranchisorListView(generic.ListView):
    model = Franchisor
    fields = "__all__"
    success_url = reverse_lazy("franchise:franchisor-list")
    paginate_by = 5


class FranchiseListView(generic.ListView):
    model = Franchise
    fields = "__all__"
    success_url = reverse_lazy("franchise:franchise-list")
    paginate_by = 5

class WorkerListView(generic.ListView):
    model = Worker
    fields = "__all__"
    success_url = reverse_lazy("franchise:worker-list")
    paginate_by = 5

class FranchiseeListView(generic.ListView):
    model = Franchisee
    success_url = reverse_lazy("franchise:franchisee-list")
    paginate_by = 5

