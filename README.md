# HealthCare Project

## Overview
The HealthCare project is a web-based application designed to manage healthcare-related data and operations. It is built using Django, a high-level Python web framework, and follows the Model-View-Template (MVT) architectural pattern.

## Features
- User authentication and authorization
- Management of healthcare data
- RESTful API endpoints for integration
- Database seeding for initial data setup

## Project Structure
```
requirements.txt
backend/
    app.py
    db.sqlite3
    manage.py
    backend/
        __init__.py
        asgi.py
        settings.py
        urls.py
        wsgi.py
    healthcare/
        __init__.py
        admin.py
        apps.py
        models.py
        serializers.py
        tests.py
        urls.py
        views.py
        management/
            commands/
                seed.py
        migrations/
            __init__.py
            0001_initial.py
```

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/venu0807/HealthCare.git
   ```

2. Navigate to the project directory:
   ```bash
   cd HealthCare
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Apply migrations:
   ```bash
   python manage.py migrate
   ```

5. Seed the database (optional):
   ```bash
   python manage.py seed
   ```

6. Run the development server:
   ```bash
   python manage.py runserver
   ```

## Usage
- Access the application at `http://127.0.0.1:8000/`.
- Use the provided API endpoints for integration.

## Contributing
1. Fork the repository.
2. Create a new branch for your feature or bugfix:
   ```bash
   git checkout -b feature-name
   ```
3. Commit your changes:
   ```bash
   git commit -m "Description of changes"
   ```
4. Push to your branch:
   ```bash
   git push origin feature-name
   ```
5. Create a pull request.

## License
This project is licensed under the MIT License. See the LICENSE file for details.
