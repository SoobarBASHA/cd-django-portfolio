from django.db import models

class Student(models.Model):
    MAJOR = (
        ("CSCI-BS", "BS in Computer Science"),
        ("CPEN-BS", "BS in Computer Engineering"),
        ("BIGD-BI", "BI in Game Design and Development"),
        ("BICS-BI", "BI in Computer Science"),
        ("BISC-BI", "BI in Computer Security"),
        ("CSCI-BA", "BA in Computer Science"),
        ("DASE-BS", "BS in Data Analytics and Systems Engineering"),
    )

    name = models.CharField(max_length=200)
    email = models.EmailField("MSU Email")
    major = models.CharField(max_length=200, choices=MAJOR, blank=True)

    def __str__(self):
        return self.name
    
# Creates another Django model
class Portfolio(models.Model):
    # This is the important relationship, student is the name of the field that connects to a Student object.
    # And the OneToOneField tells Django that one Portfolio may connect to one Student and vice versa.
    student = models.OneToOneField(
        Student,
        # CASCADE is like a domino effect. 
        # If the Student is deleted, this line also deletes the Porfolio that depends on that Student.
        on_delete=models.CASCADE
    )
    # This line stores text such as "Hassan's Portfolio"
    title = models.CharField(max_length=200)
    # This line stores an email.
    contact_email = models.EmailField()
    # This line stores True or False, the defualt here is True which means Django starts the Portfolio as active.
    is_active = models.BooleanField(default=True)
    # This line stores longer text. blank=True means it's allowed to be empty.
    about = models.TextField(blank=True)

    # This section tells Django how a Portfolio shoul appear when it's displayed in the admin.
    # So instead of "Portfolio object (1)", you will see something like "Hassan's Portfolio" for example.
    def __str__(self):
        return self.title

# Portolfio Model
class Portfolio(models.Model):
    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE
    )
    title = models.CharField(max_length=200)
    contact_email = models.EmailField()
    is_active = models.BooleanField(default=True)
    about = models.TextField(blank=True)

    def __str__(self):
        return self.title

# Project model
class Project(models.Model):
    # Connects each Project to one Portfolio
    # A Portfolio can have multiple Projects
    portfolio = models.ForeignKey(
        Portfolio,
        on_delete=models.CASCADE
    )
    # Stores the project's name
    title = models.CharField(max_length=200)
    # Stores the project's description
    description = models.TextField()
    # Displays the project's title in the admin

    def __str__(self):
        return self.title