# Church Project

## Overview
This project is a Django web application designed for managing church activities, events, and member information. It provides a user-friendly interface for both administrators and church members.

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd church
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```

4. **Run migrations:**
   ```
   python manage.py migrate
   ```

5. **Start the development server:**
   ```
   python manage.py runserver
   ```

## Usage
- Access the application at `http://127.0.0.1:8000/`.
- Admin functionalities can be accessed through the Django admin interface.

## Directory Structure
- `manage.py`: Command-line utility for interacting with the project.
- `requirements.txt`: Lists project dependencies.
- `.gitignore`: Specifies files to be ignored by Git.
- `church/`: Contains the main Django project files.
- `apps/core/`: Contains the core application files.
- `templates/`: Contains HTML templates.
- `static/`: Contains static files like CSS, JavaScript, and fonts.
- `media/`: Directory for user-uploaded files.
- `docs/`: Documentation related to the project.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any suggestions or improvements.