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
]