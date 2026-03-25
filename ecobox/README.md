# EcoBox

EcoBox is a Django web project for an eco-initiative service with multi-page navigation, FAQ, contacts, and partner submission flows.

## Requirements
- Python 3.12+
- pip

## Installation
```bash
python -m venv venv
# Windows
venv\\Scripts\\activate
# macOS/Linux
# source venv/bin/activate

pip install -r requirements.txt
```

## Run project
```bash
python manage.py migrate
python manage.py runserver
```

Open in browser:
- http://127.0.0.1:8000/

## Project structure (main)
- `manage.py`
- `ecobox/` (project settings/urls)
- `core/` (app)
- `templates/`
- `static/`
- `media/`

## Notes
- `db.sqlite3`, `.env`, `media/`, and `staticfiles/` are ignored by Git via `.gitignore`.
