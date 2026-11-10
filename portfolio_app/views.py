from django.shortcuts import render

# Import the Student and Portfolio models
from .models import Student, Portfolio, Project

# Imports the built-in class for displaying lists or records
from django.views.generic import ListView, DetailView

# Provides a named URL
from django.urls import reverse_lazy, reverse

# Imports views for creating, updating, and deleting
from django.views.generic.edit import CreateView, UpdateView, DeleteView

# All or nothing
from django.db import transaction

def index(request):
    # Retreive students all students
    active_students = Student.objects.all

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

"""
STUDENT STUFF
"""

class StudentListView(ListView):
    model = Student
    template_name = 'portfolio_app/student_list.html'
    context_object_name = 'students'

class StudentDetailView(DetailView):
    model = Student
    template_name = 'portfolio_app/student_detail.html'
    context_object_name = 'student'

class StudentCreateView(CreateView):
    model = Student
    fields = ['name', 'email', 'major']
    template_name = 'portfolio_app/student_form.html'
    success_url = reverse_lazy('student-list')

    @transaction.atomic
    def form_valid(self, form):
        response = super().form_valid(form)
        new_student = self.object
        Portfolio.objects.create(
            student=new_student,
            title=f"{new_student.name}'s Portfolio"[:200],
            contact_email=new_student.email,
            is_active=True
        )

        return response

class StudentUpdateView(UpdateView):
    model = Student
    fields = ['name', 'email', 'major']
    template_name = 'portfolio_app/student_form.html'
    success_url = reverse_lazy('student-list')

class StudentDeleteView(DeleteView):
    model = Student
    fields = ['name', 'email', 'major']
    template_name = 'portfolio_app/student_confirm_delete.html'
    success_url = reverse_lazy('student-list')

class PortfolioDetailView(DetailView):
    model = Portfolio
    template_name = 'portfolio_app/portfolio_detail.html'
    context_object_name = 'portfolio'

class ProjectCreateView(CreateView):
    model = Project
    fields = ['portfolio', 'title', 'description']
    template_name = 'portfolio_app/project_form.html'

    # This is specifically for each unique student
    def get_success_url(self):
        return reverse(
            'portfolio-detail',
            kwargs={'pk': self.object.portfolio_id}
        )

class ProjectUpdateView(UpdateView):
    model = Project
    fields = ['title', 'description']
    template_name = 'portfolio_app/project_form.html'

    def get_success_url(self):
        return reverse(
            'portfolio-detail',
            kwargs={'pk': self.object.portfolio_id}
        )
    
class ProjectDeleteView(DeleteView):
    model = Project
    template_name = 'portfolio_app/project_confirm_delete.html'

    def get_success_url(self):
        return reverse(
            'portfolio-detail',
            kwargs={'pk': self.object.portfolio_id}
        )