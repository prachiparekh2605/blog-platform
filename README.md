# Blog Platform

A full-stack Blog Platform developed using Flask and MySQL. Users can register, log in securely, create blog posts with images, edit or delete their posts, and interact through comments.

---

## Features

- User Registration & Login
- Secure Authentication using Flask-Login
- Password Hashing with Flask-Bcrypt
- Create, Edit & Delete Blog Posts
- Upload Images
- Comment System
- Search Blog Posts
- Responsive Bootstrap 5 Interface
- MySQL Database Integration
- SQLAlchemy ORM

---

## Technology Stack

### Frontend
- HTML5
- CSS3
- Bootstrap 5
- Jinja2 Templates

### Backend
- Python
- Flask

### Database
- MySQL
- SQLAlchemy ORM

### Authentication & Security
- Flask-Login
- Flask-Bcrypt
- Flask-WTF
- CSRF Protection

### File Handling
- Werkzeug (secure_filename)

### Version Control
- Git
- GitHub

### Development Tools
- Visual Studio Code
- Python Virtual Environment (venv)

---

## Project Structure

```
blog-platform/
│
├── app/
│   ├── models/
│   ├── routes/
│   ├── forms/
│   ├── templates/
│   └── static/
│
├── migrations/
├── run.py
├── config.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

1. Clone the repository

```bash
git clone <repository-url>
```

2. Navigate to the project

```bash
cd blog-platform
```

3. Create a virtual environment

```bash
python -m venv venv
```

4. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

5. Install dependencies

```bash
pip install -r requirements.txt
```

6. Configure the `.env` file with your MySQL credentials.

7. Run the application

```bash
python run.py
```

---

## Author

Prachi Parekh