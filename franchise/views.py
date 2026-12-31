from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import generic
from django.views.decorators.http import require_POST

from franchise.forms import FranchiseeCreationForm, FranchiseeUpdateForm, FranchiseeDeleteForm, FranchiseeSearchForm, \
    WorkerSearchForm, FranchiseSearchForm, FranchisorSearchForm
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

@login_required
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


class FranchisorListView(LoginRequiredMixin, generic.ListView):
    model = Franchisor
    fields = "__all__"
    paginate_by = 5

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(object_list=object_list, **kwargs)
        name = self.request.GET.get("name", "")
        context["search_form"] = FranchisorSearchForm(
            initial={"name": name})
        return context

    def get_queryset(self):
        queryset = super().get_queryset()
        name = self.request.GET.get("name")

        if name:
            queryset = queryset.filter(name__icontains=name)

        return queryset


class FranchisorDetailView(LoginRequiredMixin, generic.DetailView):
    model = Franchisor
    queryset = Franchisor.objects.prefetch_related("franchises")


class FranchisorCreationView(LoginRequiredMixin, generic.CreateView):
    model = Franchisor
    fields = "__all__"
    success_url = reverse_lazy("franchise:franchisor-list")


class FranchisorUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Franchisor
    fields = "__all__"
    success_url = reverse_lazy("franchise:franchisor-list")


class FranchisorDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = Franchisor
    success_url = reverse_lazy("franchise:franchise-list")


class FranchiseListView(LoginRequiredMixin, generic.ListView):
    model = Franchise
    fields = "__all__"
    paginate_by = 5

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(object_list=object_list, **kwargs)
        location = self.request.GET.get("location", "")
        context["search_form"] = FranchiseSearchForm(
            initial={"location": location})
        return context

    def get_queryset(self):
        queryset = super().get_queryset()
        location = self.request.GET.get("location")

        if location:
            queryset = queryset.filter(location__icontains=location)

        return queryset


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


class FranchiseCreationView(LoginRequiredMixin, generic.CreateView):
    model = Franchise
    fields = "__all__"
    success_url = reverse_lazy("franchise:franchise-list")


class FranchiseUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Franchise
    fields = "__all__"
    success_url = reverse_lazy("franchise:franchise-list")


class FranchiseDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = Franchise
    success_url = reverse_lazy("franchise:franchise-list")


class WorkerListView(LoginRequiredMixin, generic.ListView):
    model = Worker
    fields = "__all__"
    paginate_by = 5

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["search_form"] = WorkerSearchForm(self.request.GET)
        return context

    def get_queryset(self):
        queryset = Worker.objects.select_related("franchise__franchisor")
        form = WorkerSearchForm(self.request.GET)
        if form.is_valid():
            for word in form.cleaned_data["name"].split():
                queryset = queryset.filter(
                    Q(first_name__icontains=word)
                    | Q(last_name__icontains=word)
                )
        return queryset


class WorkerDetailView(LoginRequiredMixin, generic.DetailView):
    model = Worker
    queryset = Worker.objects.select_related("franchise")


class WorkerCreationView(LoginRequiredMixin, generic.CreateView):
    model = Worker
    fields = "__all__"
    success_url = reverse_lazy("franchise:worker-list")


class WorkerUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Worker
    fields = "__all__"
    success_url = reverse_lazy("franchise:franchise-list")

class WorkerDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = Worker
    success_url = reverse_lazy("franchise:worker-list")


class FranchiseeListView(LoginRequiredMixin, generic.ListView):
    model = Franchisee
    paginate_by = 5

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(object_list=object_list, **kwargs)
        username = self.request.GET.get("username", "")
        context["search_form"] = FranchiseeSearchForm(
            initial={"username": username})
        return context

    def get_queryset(self):
        queryset = super().get_queryset()
        username = self.request.GET.get("username")

        if username:
            queryset = queryset.filter(username__icontains=username)

        return queryset


class FranchiseeDetailView(LoginRequiredMixin, generic.DetailView):
    model = Franchisee
    queryset = Franchisee.objects.prefetch_related("franchises")

class FranchiseeCreationView(LoginRequiredMixin, generic.CreateView):
    model = Franchisee
    form_class = FranchiseeCreationForm
    success_url = reverse_lazy("franchise:franchisee-list")


class FranchiseeUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Franchisee
    form_class = FranchiseeUpdateForm
    success_url = reverse_lazy("franchise:franchisee-list")


class FranchiseeDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = Franchisee
    form_class = FranchiseeDeleteForm
    success_url = reverse_lazy("franchise:franchisee-list")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.object
        return kwargs
