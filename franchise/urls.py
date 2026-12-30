from django.urls import path

from franchise.views import (
    index,
    FranchisorListView,
    FranchiseListView,
    WorkerListView,
    FranchiseeListView,
    FranchisorDetailView,
    FranchiseDetailView,
    WorkerDetailView,
    FranchiseeDetailView,

)

urlpatterns = [
    path("", index, name="index"),
    path(
        "franchisors/",
        FranchisorListView.as_view(),
        name="franchisor-list",
    ),
    path(
        "franchisors/<int:pk>/",
        FranchisorDetailView.as_view(),
        name="franchisor-detail",
    ),
    path(
        "franchises/",
        FranchiseListView.as_view(),
        name="franchise-list",
    ),
    path(
        "franchises/<int:pk>/",
        FranchiseDetailView.as_view(),
        name="franchise-detail",
    ),
    path(
        "workers/",
        WorkerListView.as_view(),
        name="worker-list",
    ),
    path(
        "workers/<int:pk>/",
        WorkerDetailView.as_view(),
        name="worker-detail",
    ),
    path(
        "franchisees/",
        FranchiseeListView.as_view(),
        name="franchisee-list",
    ),
    path(
        "franchisees/<int:pk>/",
        FranchiseeDetailView.as_view(),
        name="franchisee-detail",
    )
]

app_name = "franchise"
