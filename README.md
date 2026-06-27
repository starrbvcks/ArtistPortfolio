# Manisa Portfolio

A small Django portfolio site for showcasing watercolor artworks.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/` for the portfolio and `http://127.0.0.1:8000/admin/` to add new artworks.

If no artworks have been added in the admin yet, the home page shows the bundled sample images from `static/gallery/images/`.
