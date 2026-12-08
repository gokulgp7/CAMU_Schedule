# CAMU Schedule

A responsive and visually appealing CAMU Schedule web page built with Django and Bootstrap.

## Aim
To design a responsive and visually appealing CAMU Schedule using Bootstrap.

## Design Steps
1. Clone the repository from GitHub.
2. Create Django Admin project.
3. Create a New App under the Django Admin project.
4. Add the Bootstrap CDN link inside the `<head>` section.
5. Insert a table element with Bootstrap table classes.
6. Construct the complete table.
7. Add a header/footer displaying copyright information.
8. Publish the website in the LocalHost.

## Project Structure
```
CAMU/
├── camu_project/          # Django project settings
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── schedule_app/          # Django app
│   ├── templates/
│   │   └── schedule.html  # Bootstrap schedule page
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── manage.py
└── README.md
```

## How to Run
1. Install Django:
   ```bash
   pip install django
   ```
2. Run migrations:
   ```bash
   python manage.py migrate
   ```
3. Start the development server:
   ```bash
   python manage.py runserver
   ```
4. Open in browser:
   ```
   http://127.0.0.1:8000/
   ```

## Program
- **`manage.py`** - Django command-line utility.
- **`camu_project/settings.py`** - Project configuration (includes `schedule_app`).
- **`camu_project/urls.py`** - Root URL routing.
- **`schedule_app/views.py`** - View that passes timetable data to the template.
- **`schedule_app/urls.py`** - App URL routing.
- **`schedule_app/templates/schedule.html`** - Responsive Bootstrap timetable page with header, student info, schedule table, legend, and footer.

## Output
The application displays a responsive weekly CAMU class schedule with:
- A branded navigation header
- Student information cards
- A color-coded weekly timetable (theory, lab, activities, mentoring)
- Break rows for short break and lunch
- A legend and a copyright footer

## Result
A responsive and visually appealing CAMU Schedule web page using Bootstrap is designed successfully.
