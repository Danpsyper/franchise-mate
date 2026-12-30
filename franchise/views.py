from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import generic
from django.views.decorators.http import require_POST

from franchise.models import Franchisor, Worker, Franchise, Franchisee


@login_required
@require_POST
def toggle_franchise_assign(request, pk):
    franchise = get_object_or_404(Franchise, pk=pk)
    if franchise.franchisee == request.user:
        franchise.franchisee = None
        franchise.save()
    elif franchise.franchisee is None:
        franchise.franchisee = request.user
        franchise.save()
    return redirect("franchise:franchise-detail", pk=pk)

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
    paginate_by = 5

class FranchisorDetailView(LoginRequiredMixin, generic.DetailView):
    model = Franchisor
    queryset = Franchisor.objects.prefetch_related("franchises")


class FranchiseListView(generic.ListView):
    model = Franchise
    fields = "__all__"
    paginate_by = 5


class FranchiseDetailView(LoginRequiredMixin, generic.DetailView):
    model = Franchise
    queryset = Franchise.objects.select_related(
        "franchisor", "franchisee"
    ).prefetch_related("workers")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["same_location"] = Franchise.objects.filter(
            location=self.object.location
        ).exclude(pk=self.object.pk).select_related("franchisor")
        return context


class WorkerListView(generic.ListView):
    model = Worker
    fields = "__all__"
    paginate_by = 5

class WorkerDetailView(LoginRequiredMixin, generic.DetailView):
    model = Worker
    queryset = Worker.objects.select_related("franchise")


class FranchiseeListView(generic.ListView):
    model = Franchisee
    paginate_by = 5

class FranchiseeDetailView(LoginRequiredMixin, generic.DetailView):
    model = Franchisee
    queryset = Franchisee.objects.prefetch_related("franchises")

