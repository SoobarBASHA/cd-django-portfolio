from django.urls import path
from . import views

urlpatterns = [
    # Homepage: http://http://127.0.0.1:8000/
    path('', views.index, name='index'),

    # Student list: http://http://127.0.0.1:8000/students/
    path(
        'students/',
        views.StudentListView.as_view(),
        name='student-list'
    ),

    # Displays information about a specific student
    path(
        'students/<int:pk>/',
        views.StudentDetailView.as_view(),
        name='student-detail'
    ),

    # Displays one Portfolio using its pk
    path(
        'portfolios/<int:pk>/',
        views.PortfolioDetailView.as_view(),
        name='portfolio-detail'
    ),

    # Displays the form for creating a new Student
    path(
        'students/create/',
        views.StudentCreateView.as_view(),
        name='student-create'
    ),

    # Edit the selected Student
    path(
        'students/<int:pk>/update/',
        views.StudentUpdateView.as_view(),
        name='student-update'
    ),

    # Delete the selected Student
    path(
        'students/<int:pk>/delete/',
        views.StudentDeleteView.as_view(),
        name='student-delete'
    ),

    # Displays the form to create a ne project under a specified Student's portfolio
    path(
        'projects/create/',
        views.ProjectCreateView.as_view(),
        name='project-create'
    ),

    # Updates the selected Project
    path(
        'projects/<int:pk>/update/',
        views.ProjectUpdateView.as_view(),
        name='project-update'
    ),

    # Deletes the selected Project
    path(
        'projects/<int:pk>/delete/',
        views.ProjectDeleteView.as_view(),
        name='project-delete'
    ),
]