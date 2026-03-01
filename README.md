# Django Beginner Project

A minimal Django project to learn the basics.

## Setup (first time)

1. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate    # Windows
   # or: source venv/bin/activate   # Mac/Linux
   ```

2. **Install Django**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

4. Open **http://127.0.0.1:8000/** in your browser.

## API (JSON endpoints)

- **GET** http://127.0.0.1:8000/api/ – API welcome and list of endpoints
- **GET** http://127.0.0.1:8000/api/hello/ – `{"message": "Hello, World!"}`
- **GET** http://127.0.0.1:8000/api/hello/?name=YourName – custom greeting

## Project structure (what each part does)

- **myproject/** – The main project folder (configuration).
  - **settings.py** – Database, apps, security, etc.
  - **urls.py** – Top-level URL routing (which URL goes to which app).
- **pages/** – One “app” (a small piece of your site).
  - **views.py** – Functions that handle a request and return a response.
  - **urls.py** – URL routes for this app.
  - **templates/** – HTML templates.
- **manage.py** – Command-line tool to run server, migrations, etc.

## Useful commands

- `python manage.py runserver` – Start the dev server
- `python manage.py makemigrations` – Create migration files after model changes
- `python manage.py migrate` – Apply migrations to the database
- `python manage.py startapp myapp` – Create a new app

## Next steps to learn

1. Add a new URL in `pages/urls.py` and a new view in `pages/views.py`.
2. Create a new app: `python manage.py startapp blog` and add it to `INSTALLED_APPS`.
3. Learn about **models** (database tables) in the Django docs.
