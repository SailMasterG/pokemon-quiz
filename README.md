# Pokémon Quiz - Code in Place Final Project

## Description
A web-based interactive quiz application built with Python and Django. This project tests your knowledge of the Pokémon world and ranks your expertise based on your score. It was created as my final project for Code in Place 2026.

## Features
- **Interactive Web UI:** Navigate seamlessly between questions.
- **Dynamic Scoring:** Calculates your score and assigns a unique Pokémon rank (from "Rookie" to "Pokémon Master") using Python logic.
- **Visual Celebrations:** A custom JavaScript confetti animation triggers on the results page to celebrate winning.
- **Responsive Design:** Clean layout styled with custom CSS and Google Fonts.

## Technologies Used
- **Backend:** Python 3, Django Web Framework
- **Frontend:** HTML, CSS, JavaScript (Canvas Confetti)
- **Database:** SQLite3

## How to Run Locally
1. Clone this repository or download the project files.
2. Navigate to the project directory: `cd quizz_django`
3. Create a virtual environment: `python -m venv venv`
4. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`
5. Install Django: `pip install django`
6. Run migrations: `python manage.py migrate`
7. Create a superuser to add questions (optional): `python manage.py createsuperuser`
8. Start the development server: `python manage.py runserver`
9. Open your browser and go to `http://127.0.0.1:8000`

## Acknowledgements
Special thanks to the Stanford Code in Place 2026 team and my Section Leader for the amazing journey!