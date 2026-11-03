from django.shortcuts import render
# Import the Student and Portfolio models
from .models import Student, Portfolio, Project
# Imports the built-in class for displaying lists fo records
from django.views.generic import ListView, DetailView

def index(request):
    # Retreive students who have an active portfolio
    active_students = Student.objects.filter(
        # Django follows the relationship from Student to Portfolio
        portfolio__is_active=True
    )

    # Retrieve active portfolios
    active_portfolios = Portfolio.objects.filter(
        is_active=True
    )

    # Retrieve active projects
    active_projects = Project.objects.filter(
        portfolio__is_active=True
    )

    # Renders the HTML page using this information from the database
    return render(
        request,
        'portfolio_app/index.html',
        {'active_students':active_students} |
        {'active_portfolios':active_portfolios} |
        {'active_projects':active_projects}
    )

class StudentListView(ListView):
    model = Student
    template_name = 'portfolio_app/student_list.html'
    context_object_name = 'students'

class StudentDetailView(DetailView):
    model = Student
    template_name = 'portfolio_app/student_detail.html'
    context_object_name = 'student'

class PortfolioDetailView(DetailView):
    model = Portfolio
    template_name = 'portfolio_app/portfolio_detail.html'
    context_object_name = 'portfolio'