# StudentHub – Student Management System

StudentHub is a web-based Student Management System developed using Python and Flask. It provides a simple and modern interface for managing student records efficiently.

## Features

- Dashboard with student statistics
- Add new student records
- View individual student profiles
- Edit student information
- Delete student records
- Search students by name, email, department, or course
- Export student records to CSV
- SQLite database integration
- Responsive user interface

## Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript
- Jinja2

## Project Structure

```text
StudentHub/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
│
├── database/
│   └── studenthub.db
│
├── templates/
│   ├── index.html
│   ├── add_student.html
│   ├── edit_student.html
│   └── student_details.html
│
└── static/
    ├── style.css
    └── script.js
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate into the project:

```bash
cd StudentHub
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate it on Windows:

```powershell
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
python app.py
```

7. Open in your browser:

```text
http://127.0.0.1:5000
```

## Database

StudentHub uses SQLite to store student information, including names, email addresses, phone numbers, departments, courses, and academic years.

## Author

Developed as part of a Python Development Internship.