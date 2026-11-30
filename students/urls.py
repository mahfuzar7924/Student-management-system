from django.urls import path

from .views import (
    StudentCreateView,
    StudentDeleteView,
    StudentListView,
    StudentUpdateView,
)

urlpatterns = [
    path("", StudentListView.as_view(), name="student_list"),
    path("students/add/", StudentCreateView.as_view(), name="student_create"),
    path("students/<int:pk>/edit/", StudentUpdateView.as_view(), name="student_update"),
    path(
        "students/<int:pk>/delete/",
        StudentDeleteView.as_view(),
        name="student_delete",
    ),
]
