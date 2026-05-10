from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from .forms import TaskForm

# This view handles the home page — reads tasks from the session and displays them
def index(request):
    tasks = request.session.get('tasks', [])
    return render(request, 'myapp/index.html', {'tasks': tasks})

# This view handles both showing the form (GET) and processing it (POST)
def add(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data['title']
            request.session['tasks'] = request.session.get('tasks', []) + [title]
            return HttpResponseRedirect(reverse('myapp:index'))
    else:
        form = TaskForm()
    return render(request, 'myapp/add.html', {'form': form})
