# StudyBuddy 📚

StudyBuddy is a Django web application that helps you keep track of your study tasks. You can add tasks through a form, and the app stores them in your browser session so each user sees only their own personal task list. The project demonstrates core Django concepts including routing, views, templates, forms, sessions, and static files.

## What the Tests Cover

The test suite in `myapp/tests.py` covers three areas. First, Python unit tests verify a standalone `format_task_title()` function using multiple inputs and edge cases including empty strings, whitespace-only input, and non-string values. Second, Django model tests verify that `Task` and `Subject` model instances are saved correctly to the database, that model methods return the right values, and that the ForeignKey relationship between Task and Subject works correctly. Third, Django view tests use Django's test client to check that pages return the correct HTTP status codes, render the right templates, contain expected content, and that form submissions redirect properly.

## GitHub Actions Workflow

The `.github/workflows/django.yml` file sets up a CI (Continuous Integration) workflow that runs automatically every time code is pushed to the repository. It uses a Ubuntu environment, sets up Python 3.11, installs all dependencies from `requirements.txt`, and runs `python manage.py test` to execute the full test suite. If any test fails, the workflow is marked as failed and you can see the details in the Actions tab on GitHub.

## How to Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/StudyBuddy.git
   cd StudyBuddy
   ```

2. **Install dependencies**
   ```bash
   pip3 install -r requirements.txt
   ```

3. **Run migrations**
   ```bash
   python3 manage.py migrate
   ```

4. **Run the test suite**
   ```bash
   python3 manage.py test
   ```

5. **Start the development server**
   ```bash
   python3 manage.py runserver
   ```

6. Open your browser at `http://127.0.0.1:8000/`

## Project Structure

```
StudyBuddy/
├── .github/workflows/
│   └── django.yml          # GitHub Actions CI workflow
├── myproject/
│   ├── settings.py
│   └── urls.py
├── myapp/
│   ├── static/myapp/styles.css
│   ├── templates/myapp/
│   │   ├── layout.html
│   │   ├── index.html
│   │   └── add.html
│   ├── models.py           # Task and Subject models
│   ├── tests.py            # Full test suite
│   ├── forms.py
│   ├── urls.py
│   └── views.py
└── manage.py
```
