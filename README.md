Django Chat App (with Regex Filtering)
A lightweight, web-based chat application built using Django. It supports real-time communication, user authentication, and regex-powered message filtering for smart content handling.

Features:
User Registration & Login
Chat rooms or global chat
Regex-based message filtering (e.g., detect commands, highlight URLs/emails, censor words)
Chat history with timestamps
Responsive UI with Bootstrap (optional)
CSRF protection and secure forms

Tech Stack:
Backend: Django (Python)
Frontend: HTML, CSS, Bootstrap, JavaScript
Database: SQLite (default), easy to migrate to PostgreSQL/MySQL
Regex Usage: Python's re module to:
Filter inappropriate content
Detect chat commands (e.g., /clear, /shrug)
Parse URLs, hashtags, mentions, etc.

Setup Instructions:-
Clone the repository:
git clone https://github.com/yourusername/django-chat-regex.git
cd django-chat-regex

Create and activate virtual environment:
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

Install dependencies:
pip install -r requirements.txt

Apply migrations:
python manage.py migrate

Run the development server:
python manage.py runserver
