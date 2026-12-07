# School Management System (Lao localization)

A Django web app that school administrators use to manage student and staff records, academic sessions and terms, exam results, and fee invoices.

> **About this project.** This is a fork of the open-source
> [Django-School-Management-System](https://github.com/adigunsherif/Django-School-Management-System)
> by Adigun Sherif (MIT License). I used it as a base while I was a student,
> to learn Django and to adapt it for a Lao-speaking school. The section
> [What I changed](#what-i-changed) lists my own work.

## Features

From the original project:

- Student and staff records (create, edit, list, detail pages)
- Academic sessions, terms, classes and subjects
- Result entry and result sheets per class
- Invoices and receipts for school fees
- Site settings (school name, address and so on)
- Admin login (students and staff cannot log in)

## What I changed

| Change | Why |
|---|---|
| **Lao-language navigation.** The sidebar menu is translated to Lao (ຈັດການຂໍ້ມູນນັກຮຽນ, ອາຈານ, ປີ, ເທີມ, ວິຊາຮຽນ, ຫ້ອງຮຽນ). | The target users are Lao school staff. |
| **Flatter menu.** Sessions, terms, subjects and classes are top-level links instead of a collapsed sub-menu. | These pages are used every day, so they should be one click away. |
| **Longer term names.** `AcademicTerm.name` grew from 20 to 255 characters, with a migration (`corecode/0005`). | Term names written in Lao did not fit in 20 characters. |
| **No crash without a current session or term.** Middleware, the context processor and the "current session" view now handle having no current session or term, instead of raising `DoesNotExist` or `AttributeError` on every page. Tests in `apps/corecode/tests/test_context_processors.py`. | On a fresh database, or after the current term was deleted, the whole site went down. |
| **Upgraded to Django 5.0 and Python 3.13.** | The original pinned Django 3.2, which is no longer supported. |
| Small UI tweaks, such as centering the school name in the sidebar. | |

## Tech stack

Python 3.13 · Django 5.0 · SQLite · AdminLTE 3 (Bootstrap 4) · jQuery DataTables

## Getting started

```bash
git clone https://github.com/KONGCHAN-999/student-management-system.git
cd student-management-system

python -m venv venv
# Windows (cmd):        venv\Scripts\activate.bat
# Windows (PowerShell): .\venv\Scripts\Activate.ps1
# macOS / Linux:        source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000 and log in with the demo admin account that `migrate` creates:

```
username: admin
password: admin123
```

If port 8000 is in use, run `python manage.py runserver 8080`.

## Running tests

```bash
python manage.py test
```

## Note on production use

This is a portfolio and learning project. The settings are for local development only (`DEBUG = True`, a hard-coded `SECRET_KEY`, a default admin password). Change these before you deploy it anywhere.

## License

MIT. See [LICENSE.txt](LICENSE.txt). Original work © 2020 Adigun Sherif.
