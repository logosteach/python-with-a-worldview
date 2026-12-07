# Project 2: End of Lesson 5 Results

Copyright © 2026 John C. Partridge and LogosTeach.

These files are for educational purposes only. The copyright and trademark of these files belong to John C. Partridge and LogosTeach.

This folder is a snapshot of your Django **Prayer Journal** (Chapter 11, *Python with a Worldview* Edition 1) exactly as it should look at the **end of Lesson 5: Styling with Bootstrap**.

Everything from Lesson 4, now dressed up with **Bootstrap 5.3**: a navigation bar, a home page carousel, styled lists, buttons, and forms, and a `STATIC_ROOT` setting that is ready for the live server.

Use it to check your own work, or to find the one file that is giving you trouble. Please do the lesson yourself first. You learn far more from typing the code and making mistakes than from copying a finished folder!

* Lesson: [Styling with Bootstrap](../../chapter_011/005_styling_with_bootstrap.md)
* All of the Project 2 snapshots: [Project 2](../README.md)

## What changed in this lesson

* Updated: `prayer_journal/settings.py` (adds `STATIC_ROOT`)
* New: `static/css/custom.css`
* Rewritten templates: `base.html`, `index.html`, `topics.html`, `topic.html`, `new_topic.html`, `new_entry.html`, and `edit_entry.html`

## What is in this folder

```text
end_of_lesson_five_results/
├── accounts/
│   ├── migrations/
│   │   └── __init__.py
│   ├── templates/
│   │   └── registration/
│   │       ├── login.html
│   │       └── register.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── journal/
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   ├── 0002_topic_owner.py
│   │   └── __init__.py
│   ├── templates/
│   │   └── journal/
│   │       ├── base.html
│   │       ├── edit_entry.html
│   │       ├── index.html
│   │       ├── new_entry.html
│   │       ├── new_topic.html
│   │       ├── topic.html
│   │       └── topics.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── prayer_journal/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── static/
│   ├── css/
│   │   └── custom.css
│   └── resources/
│       └── images/
│           └── PUT_IMAGES_HERE.txt
├── .gitignore
├── manage.py
├── README.md
├── requirements.txt
└── spec.md
```

A note on the path comments: the first line of most files says something like `# project_2/journal/models.py`. In the lessons, your root folder is named `project_2`, so these comments match the lessons. This snapshot folder is the contents of that `project_2` folder.

## How to run it

1. Open a terminal **inside this folder** (the one that contains `manage.py`).
2. Create a virtual environment with Python 3.13.

   * Windows (PowerShell): `py -3.13 -m venv .venv`
   * macOS: `python3.13 -m venv .venv`

3. Turn it on.

   * Windows (PowerShell): `.venv\Scripts\Activate.ps1`
   * Windows (Command Prompt): `.venv\Scripts\activate.bat`
   * macOS: `source .venv/bin/activate`

   (If PowerShell refuses, see Lesson 1, Step 3.)

4. Install the packages:

   `pip install -r requirements.txt`

5. Build the database:

   `python manage.py migrate`

6. Create your superuser (write down the username and password!):

   `python manage.py createsuperuser`

7. Start the server and visit `localhost:8000` in your browser:

   `python manage.py runserver`

Press `CTRL + C` in the terminal to stop the server.

Because this snapshot has user accounts, try these three things:

* Log in with your superuser at `localhost:8000/accounts/login/` and add a topic.
* Log out, click **Register**, and make a second account. It will not see your first account's topics.
* Type the address of one of your first account's topics while logged in as the second account. You should get "Page not found" (a 404).

## The pictures are not in this folder

This folder holds code, so the picture files are not copied here. Download them from the public repo: [chapter_011/project_images](https://github.com/logosteach/python-with-a-worldview/tree/main/chapter_011/project_images) (Lesson 1, Step 13 shows you how). Put them in this folder at:

`static/resources/images/`

This lesson uses `journal.png`, `favicon.ico`, `favicon-32x32.png`, and the three carousel pictures `slide_1.jpg`, `slide_2.jpg`, and `slide_3.jpg`. Without them the site still works, but the logo and the carousel will show broken-picture icons.

## Bootstrap is not in this folder either

Bootstrap is somebody else's code, so you download it yourself in Lesson 5, Steps 1 and 2 ([getbootstrap.com download page](https://getbootstrap.com/docs/5.3/getting-started/download/)). Copy the `css` and `js` folders from the zip into this folder's `static/` folder. The two files this project actually uses are `static/css/bootstrap.min.css` and `static/js/bootstrap.bundle.min.js`. Without them the pages work but look plain.

When you are ready for the live server, `python manage.py collectstatic` gathers everything into a `staticfiles` folder. You never need to edit anything in `staticfiles`. Django makes it fresh whenever you run the command.

## A few things to know

* There is no `db.sqlite3` in this folder. You create your own with `python manage.py migrate`.
* `SECRET_KEY` in `settings.py` is a practice key for learning on your own computer. When you start your own project, Django makes a different one for you.
* If something breaks, check the **Common Mistakes** box at the end of the lesson first!
