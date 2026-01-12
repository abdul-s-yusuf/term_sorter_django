# Term Sorter (Django demo)

A very small Django app that lets a user:
- add terms via a single input field
- view the terms as a list
- sort the list by multiple options (A→Z, Z→A, newest, oldest, shortest, longest)

## Quick start

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate

pip install -r requirements.txt

python manage.py migrate
python manage.py runserver
```

Open: http://127.0.0.1:8000/

## Docker (quick)

```bash
docker build -t term-sorter .
docker run --rm -p 8000:8000 term-sorter
# optional: restrict hosts
# docker run --rm -p 8000:8000 -e DJANGO_ALLOWED_HOSTS=localhost term-sorter
```

## Type checks

Run mypy with Django plugin:
```bash
mypy .
```

## Notes
- Uses SQLite (default).
- Sorting is driven by a `?sort=` query parameter.
- This is a demo-only project.
