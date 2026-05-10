from django import forms

# This form class defines the fields for adding a new study task
class TaskForm(forms.Form):
    title = forms.CharField(label="Task", max_length=100)
