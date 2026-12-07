# School Management System (Lao)

A Django web app for running a Lao school or college. It covers student and teacher records, enrollment, tuition fees and payments, scores, absences, and a set of printable reports. The interface is in Lao.

> **About this project.** I built this as a student project, starting from the
> open-source [Django-School-Management-System](https://github.com/adigunsherif/Django-School-Management-System)
> by Adigun Sherif (MIT License). The original covers basic student, staff,
> result and invoice records. Most of the features below were added in this
> fork. See [What this fork adds](#what-this-fork-adds).

## What this fork adds

| Area | Features |
|---|---|
| **Lao interface** | Lao menus and pages, redesigned login page and dashboard |
| **Academic setup** | Years (ປີ), terms, sessions, classes, and subjects with subject codes linked to a year |
| **Students** | Student records with photos, search, bulk upload from CSV (with a downloadable template) |
| **Teachers** | Teacher records and detail pages |
| **Enrollment and fees** | Fee schedules (ຂໍ້ມູນຄ່າຮຽນ), student enrollment (ລົງທະບຽນຮຽນ), tuition payments (ຊຳລະຄ່າຮຽນ) |
| **Scores and attendance** | Score entry per student and subject (ບັນທຶກຄະແນນ), absence records (ບັນທຶກການຂາດຮຽນ) |
| **Reports** | Enrollment, academic results, student data, class promotion (ເລື່ອນຊັ້ນ), teachers, unpaid fees (ຄ້າງຈ່າຍ) |
| **Maintenance** | Upgraded to Django 5.0 and Python 3.13, cleaned up dependencies, tests updated |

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
python manage.py createsuperuser   # choose your own username and password
python manage.py runserver
```

Open http://127.0.0.1:8000 and log in with the account you created. If port 8000 is in use, run `python manage.py runserver 8080`.

The repository does not include a database. Each new install starts empty: first add years, terms, sessions, classes and subjects, then add students.

## Running tests

```bash
python manage.py test
```

## Note on production use

This is a portfolio and learning project. The settings are for local development only (`DEBUG = True`, a hard-coded `SECRET_KEY`). Change these before you deploy it anywhere.

## License

MIT. See [LICENSE.txt](LICENSE.txt). Original work © 2020 Adigun Sherif.
