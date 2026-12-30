from django.urls import path

from franchise.views import (
    index,
    FranchisorListView,
    FranchiseListView,
    WorkerListView,
    FranchiseeListView,

)

urlpatterns = [
    path("", index, name="index"),
    path(
        "franchisors/",
        FranchisorListView.as_view(),
        name="franchisor-list",
    ),
    path(
        "franchises/",
        FranchiseListView.as_view(),
        name="franchise-list",
    ),
    path(
        "workers/",
        WorkerListView.as_view(),
        name="worker-list",
    ),
    path(
        "franchisees/",
        FranchiseeListView.as_view(),
        name="franchisee-list",
    )
]

app_name = "franchise"
