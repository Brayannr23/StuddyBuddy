"""
myapp/models.py

Defines the database models for StudyBuddy.
A model is a Python class that maps to a database table.
We add models here so we can write model tests for the assignment.
"""

from django.db import models


# Subject model — represents a study subject (e.g. Math, History)
class Subject(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    # Returns True if the subject name is not empty
    def has_name(self):
        return len(self.name) > 0


# Task model — represents a study task linked to a subject
class Task(models.Model):
    title = models.CharField(max_length=100)
    # ForeignKey links each Task to one Subject (many tasks can belong to one subject)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='tasks', null=True, blank=True)

    def __str__(self):
        return self.title

    # Returns True if the task title is not empty
    def has_title(self):
        return len(self.title) > 0
