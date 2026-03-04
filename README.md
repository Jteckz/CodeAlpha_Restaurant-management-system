# Restaurant Management System

A comprehensive Django-based application for managing a restaurant. It provides functionalities for handling events, tickets, providers, and more.

## Features
- User authentication and role management
- Event creation, viewing, and management
- PDF ticket generation and download
- Dashboard for providers to manage their events and images
- Responsive user interface

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repository_url>
   cd restaurant_project
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

## Project Structure
- `core/`: Contains the main application logic, views, models, and URLs.
- `restaurant_project/`: The Django configuration directory containing settings.py and primary urls.py.
- `static/`: Contains static assets like JavaScript, CSS, and images.
- `templates/`: Contains HTML templates.
