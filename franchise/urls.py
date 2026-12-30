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
        name="franchisor_list",
    ),
    path(
        "francchises/",
        FranchiseListView.as_view(),
        name="francchise_list",
    ),
    path(
        "workers/",
        WorkerListView.as_view(),
        name="workers_list",
    ),
    path(
        "franchisees/",
        FranchiseeListView.as_view(),
        name="franchisee_list",
    )
]