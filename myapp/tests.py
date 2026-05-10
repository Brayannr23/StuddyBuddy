"""
myapp/tests.py

Full test suite for StudyBuddy.
Covers:
  1. Python unit tests (outside Django) using unittest
  2. Django model tests
  3. Django view and client tests

Run all tests with:
    python3 manage.py test
"""

import unittest
from django.test import TestCase, Client
from django.urls import reverse
from .models import Task, Subject


# ============================================================
# PART 1 — Python Unit Tests (pure Python, no Django needed)
# These test a standalone Python function to practice unittest.
# ============================================================

def format_task_title(title):
    """
    A simple Python utility function that formats a task title.
    - Strips leading/trailing whitespace
    - Capitalizes the first letter
    - Returns None if the input is empty or not a string
    """
    if not isinstance(title, str) or title.strip() == "":
        return None
    return title.strip().capitalize()


class FormatTaskTitleTests(unittest.TestCase):

    def test_normal_title_is_formatted(self):
        # A normal title should be stripped and capitalized
        result = format_task_title("  math homework  ")
        self.assertEqual(result, "Math homework")

    def test_already_capitalized_title(self):
        # A title that is already clean should come back unchanged
        result = format_task_title("Read chapter 3")
        self.assertEqual(result, "Read chapter 3")

    def test_empty_string_returns_none(self):
        # An empty string is not a valid title — should return None
        result = format_task_title("")
        self.assertIsNone(result)

    def test_whitespace_only_returns_none(self):
        # A string with only spaces is also invalid — should return None
        result = format_task_title("   ")
        self.assertIsNone(result)

    def test_non_string_input_returns_none(self):
        # Passing a number instead of a string should return None
        result = format_task_title(123)
        self.assertIsNone(result)

    def test_bad_input_does_not_return_string(self):
        # This test intentionally checks that bad input does NOT return a string
        # It would FAIL if format_task_title incorrectly returned something for None
        result = format_task_title(None)
        self.assertFalse(isinstance(result, str))


# ============================================================
# PART 2 — Django Model Tests
# These test the Task and Subject models saved to the database.
# ============================================================

class SubjectModelTests(TestCase):

    def setUp(self):
        # setUp runs before EVERY test method in this class.
        # We create a Subject here so every test starts with fresh data.
        self.subject = Subject.objects.create(name="Mathematics")

    def test_subject_is_saved_correctly(self):
        # The subject should be saved to the database with the correct name
        subject = Subject.objects.get(name="Mathematics")
        self.assertEqual(subject.name, "Mathematics")

    def test_subject_has_name_method_returns_true(self):
        # has_name() should return True when the subject has a non-empty name
        self.assertTrue(self.subject.has_name())

    def test_subject_str_method(self):
        # The __str__ method should return the subject's name
        self.assertEqual(str(self.subject), "Mathematics")


class TaskModelTests(TestCase):

    def setUp(self):
        # Create a Subject and a Task linked to it before each test
        self.subject = Subject.objects.create(name="History")
        self.task = Task.objects.create(title="Read Chapter 5", subject=self.subject)

    def test_task_fields_are_saved_correctly(self):
        # The task should be retrievable from the database with the correct title
        task = Task.objects.get(title="Read Chapter 5")
        self.assertEqual(task.title, "Read Chapter 5")

    def test_task_has_title_method_returns_true(self):
        # has_title() should return True when the task has a non-empty title
        self.assertTrue(self.task.has_title())

    def test_task_str_method(self):
        # The __str__ method should return the task title
        self.assertEqual(str(self.task), "Read Chapter 5")

    def test_task_is_linked_to_subject(self):
        # The ForeignKey relationship should correctly link the task to its subject
        # This tests that the relationship between Task and Subject works
        task = Task.objects.get(title="Read Chapter 5")
        self.assertEqual(task.subject.name, "History")

    def test_subject_has_related_tasks(self):
        # Using related_name='tasks', we can get all tasks for a subject
        # This verifies the reverse ForeignKey relationship works
        tasks = self.subject.tasks.all()
        self.assertEqual(tasks.count(), 1)
        self.assertEqual(tasks.first().title, "Read Chapter 5")


# ============================================================
# PART 3 — Django View and Client Tests
# These test the HTTP responses from our views using Django's
# built-in test client — no real browser needed.
# ============================================================

class IndexViewTests(TestCase):

    def setUp(self):
        # Create a test client — simulates a browser making HTTP requests
        self.client = Client()

    def test_index_page_returns_200(self):
        # The home page should load successfully with status code 200
        response = self.client.get(reverse('myapp:index'))
        self.assertEqual(response.status_code, 200)

    def test_index_page_uses_correct_template(self):
        # The index view should render the index.html template
        response = self.client.get(reverse('myapp:index'))
        self.assertTemplateUsed(response, 'myapp/index.html')

    def test_index_page_contains_studybuddy(self):
        # The word "StudyBuddy" should appear somewhere on the home page
        response = self.client.get(reverse('myapp:index'))
        self.assertIn("StudyBuddy", response.content.decode())

    def test_index_shows_no_tasks_message_when_empty(self):
        # When no tasks are in the session, the empty message should appear
        response = self.client.get(reverse('myapp:index'))
        self.assertIn("No tasks yet", response.content.decode())


class AddViewTests(TestCase):

    def setUp(self):
        # Create a test client before each test
        self.client = Client()

    def test_add_page_returns_200_on_get(self):
        # A GET request to /add/ should return status 200 (show the form)
        response = self.client.get(reverse('myapp:add'))
        self.assertEqual(response.status_code, 200)

    def test_add_page_uses_correct_template(self):
        # The add view should render the add.html template
        response = self.client.get(reverse('myapp:add'))
        self.assertTemplateUsed(response, 'myapp/add.html')

    def test_add_page_contains_form(self):
        # The add page should contain a form element in the HTML
        response = self.client.get(reverse('myapp:add'))
        self.assertIn("<form", response.content.decode())

    def test_post_valid_task_redirects_to_index(self):
        # Submitting a valid task via POST should redirect to the home page
        # This tests the HttpResponseRedirect after a successful form submission
        response = self.client.post(reverse('myapp:add'), {'title': 'Study for exam'})
        self.assertRedirects(response, reverse('myapp:index'))

    def test_post_empty_task_does_not_redirect(self):
        # Submitting an empty form should NOT redirect — it should show errors
        # The form is invalid, so the user stays on the add page (status 200)
        response = self.client.post(reverse('myapp:add'), {'title': ''})
        self.assertEqual(response.status_code, 200)
