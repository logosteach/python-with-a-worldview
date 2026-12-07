# Project 2: End of Lesson 2 Results

Copyright © 2026 John C. Partridge and LogosTeach.

These files are for educational purposes only. The copyright and trademark of these files belong to John C. Partridge and LogosTeach.

This folder is a snapshot of your Django **Prayer Journal** (Chapter 11, *Python with a Worldview* Edition 1) exactly as it should look at the **end of Lesson 2: Increasing Functionality**.

Everything from Lesson 1, plus forms. You can **add a new prayer topic**, **add a new prayer entry** to a topic, and **edit an entry** after you write it.

Use it to check your own work, or to find the one file that is giving you trouble. Please do the lesson yourself first. You learn far more from typing the code and making mistakes than from copying a finished folder!

* Lesson: [Increasing Functionality](../../chapter_011/002_increasing_functionality.md)
* All of the Project 2 snapshots: [Project 2](../README.md)

## What changed in this lesson

* New file: `journal/forms.py` (`TopicForm` and `EntryForm`)
* Updated: `journal/urls.py` and `journal/views.py` with `new_topic`, `new_entry`, and `edit_entry`
* New templates: `new_topic.html`, `new_entry.html`, and `edit_entry.html`
* Updated templates: `topics.html` (link to add a topic) and `topic.html` (links to add and edit entries)

## What is in this folder

```text
end_of_lesson_two_results/
├── journal/
│   ├── migrations/
│   │   ├── 0001_initial.py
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

## The pictures are not in this folder

This folder holds code, so the picture files are not copied here. Download them from the public repo: [chapter_011/project_images](https://github.com/logosteach/python-with-a-worldview/tree/main/chapter_011/project_images) (Lesson 1, Step 13 shows you how). Put them in this folder at:

`static/resources/images/`

Lesson 1 uses `journal.png`. If you skip the pictures, the site still works. You will just see a small broken-picture icon where the logo goes.

## A few things to know

* There is no `db.sqlite3` in this folder. You create your own with `python manage.py migrate`.
* `SECRET_KEY` in `settings.py` is a practice key for learning on your own computer. When you start your own project, Django makes a different one for you.
* If something breaks, check the **Common Mistakes** box at the end of the lesson first!
