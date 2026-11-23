---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-11-22
chapter_number: 11
lesson_number: 1
lesson_title: Building An Online App - Getting Started
---

# Building An Online App - Getting Started

> [!NOTE]
> **Note:** Make sure to try each of these code snippets below on your own. Don't just read. Do! You will learn more from typing the code and making mistakes along the way than you will from just reading.

> [!IMPORTANT]
> **Updated Lesson (November 2026).** This online version of the lesson replaces the printed textbook version. Every step was re-tested from an empty folder with **Python 3.13** and **Django 5.2 LTS** (5.2.19). If the textbook and this page disagree, follow this page.

## Lesson Outline

- [Building An Online App - Getting Started](#building-an-online-app---getting-started)
  - [Lesson Outline](#lesson-outline)
  - [Introduction](#introduction)
  - [What You Will Build In This Lesson](#what-you-will-build-in-this-lesson)
  - [Before You Begin: Which Python?](#before-you-begin-which-python)
  - [Starting The Project](#starting-the-project)
    - [Step 1: Create The Root Project Folder](#step-1-create-the-root-project-folder)
    - [Step 2: Create A Specification Sheet](#step-2-create-a-specification-sheet)
    - [Step 3: Activating Scripts in Windows](#step-3-activating-scripts-in-windows)
    - [Step 4: Create A Virtual Environment](#step-4-create-a-virtual-environment)
    - [Step 5: Activating the Virtual Environment](#step-5-activating-the-virtual-environment)
    - [Step 6: Upgrade Pip / Install Django](#step-6-upgrade-pip--install-django)
  - [Step 7: Creating The Project Folder](#step-7-creating-the-project-folder)
  - [Step 8: Creating The Database](#step-8-creating-the-database)
  - [Step 9: Running The Development Server](#step-9-running-the-development-server)
  - [Step 10: Creating An App](#step-10-creating-an-app)
    - [Making Models](#making-models)
    - [Activating Our App](#activating-our-app)
    - [The Make Migrations Command](#the-make-migrations-command)
    - [The Migrate Command](#the-migrate-command)
  - [Step 11: The Default Admin Site](#step-11-the-default-admin-site)
    - [Create A Superuser Account](#create-a-superuser-account)
    - [Register Models With Admin Site](#register-models-with-admin-site)
    - [Accessing The Administrator Site](#accessing-the-administrator-site)
  - [Step 12: Making Our Home Page](#step-12-making-our-home-page)
    - [URL, View, Template Overview](#url-view-template-overview)
    - [Mapping A URL](#mapping-a-url)
    - [Writing a View](#writing-a-view)
    - [Writing A Template](#writing-a-template)
  - [Step 13: Making Things Static](#step-13-making-things-static)
  - [Step 14: Creating Even More Pages](#step-14-creating-even-more-pages)
    - [The Django Template Language](#the-django-template-language)
    - [What Is Template Inheritance?](#what-is-template-inheritance)
    - [The Parent Template](#the-parent-template)
    - [The Child Template](#the-child-template)
    - [The Topics Page](#the-topics-page)
    - [Individual Topics](#individual-topics)
  - [Lesson Checkpoint](#lesson-checkpoint)
  - [Common Mistakes](#common-mistakes)
  - [Beyond Python](#beyond-python)
  - [Challenge](#challenge)
  - [Summary](#summary)

## Introduction

Jeremiah 29:13 (NKJV) - "And you will seek Me and find Me, when you search for Me with all your heart."

In this lesson we are going to set up the basic framework of a website where the user can create topics over which they are interested in praying about. For each topic, the user can create a prayer journal entry for that topic, and then edit this entry later if they choose. This project will guide you step by step in building a web-based prayer journal application using Django, a powerful Python web framework.

Eventually, we will want the ability for the user to create their own account through a registration process so that they can have access to their own private prayer data. In addition, we want the user to be able to create, edit, and delete topics and entries, as well as log into and out of the site safely and securely. Let's get started!

## What You Will Build In This Lesson

By the end of this lesson you will have:

1. A `project_2` folder with its own virtual environment and Django 5.2 installed.
2. A Django **project** named `prayer_journal` and a Django **app** named `journal`.
3. Two models, `Topic` and `Entry`, saved in an SQLite database.
4. A superuser account so you can add topics and entries in the admin site.
5. Three pages of your own: a **home page**, a **topics page**, and a page for **each topic** that lists its entries.

> [!TIP]
> **Two names to keep straight for the whole chapter:**
> * `prayer_journal` is the **project** folder. It holds `settings.py` and the main `urls.py`.
> * `journal` is the **app** folder. It holds `models.py`, `views.py`, the app's own `urls.py`, and the `templates` folder.
>
> Mixing these two names up is the number one cause of errors in this chapter.

## Before You Begin: Which Python?

> [!NOTE]
> **Note:** Use **Python 3.13** for this chapter. Here is why. In Lesson 6 we put our site on PythonAnywhere, and the newest Python that PythonAnywhere offers is 3.13. Django 5.2 works with Python 3.10 through 3.14, but it does **not** officially support Python 3.15, which is the version python.org offers by default right now. If you only have 3.15, install 3.13 from [python.org/downloads](https://www.python.org/downloads/) as well. Both can live on your computer at the same time.

Check which versions you have by opening the terminal / command prompt and typing:

* Windows: `py --list` (shows every Python installed) and `py -3.13 --version`
* macOS / Linux: `python3.13 --version`

**Note:** As a final fall back if the suggestions above do not work, try the command `python --version` (Windows) or `python3 --version` (macOS / Linux).

## Starting The Project

Any Django project begins with a root directory. Let's focus on the step by step process on building a project. Our focus will include commands typed in the terminal, files that are created, and settings that need to be set either by default or by the user.

### Step 1: Create The Root Project Folder

Create a root project folder :file_folder: on your computer named: `project_2`. This folder will contain all your sub-folders and files relating to the Django Prayer Journal App we are about to make.

![project_2 root folder](images/first_root_folder.png)

### Step 2: Create A Specification Sheet

Open this folder in VS Code (**File > Open Folder...**) as your root project folder so that it sits at the top of the folder hierarchy.

Inside your project folder, create a markdown file named `spec.md`. A **specification sheet** is a document that contains the plans and goals of the project. Our specification sheet is going to contain three sections.

1. The software we will use in our project.
2. Our site's goals and the functionality of how our site will work.
3. How our site will look (appearance and style).

Here is what we are going to have in our specification sheet.

```markdown
## Django Prayer Journal Project

## Software

* Python 3.13
* Django 5.2 (LTS)
* Bootstrap 5.3

## Goals and Functionality

In this project we are going to create an online prayer journal. A user
will be greeted with a basic home page that will give basic information
about the site. The user will have the ability to sign in if they have
a user account already, or register with the site to create a user name
and password.

Upon logging in, the user will be greeted with a current topics page.
This page will be blank at the beginning. The user will be allowed to
create new prayer topics on this page as well as delete them. Then,
after a topic has been created, they can then enter a page dedicated
to this specific topic where they can make prayer entries.

The user will have the ability to create, edit and delete prayer
entries. A prayer entry will record the date it was created.

After the user logs in to the site the login button will turn into a
logout button. The user will be allowed to log out from the site at
any time.

## Appearance and Style

The site will be styled with Bootstrap 5.3
```

:floppy_disk: Save the `spec.md` file and then to view this file in Windows/Linux click the key-combination `CTRL + SHIFT + V`. On macOS type the key-combination `COMMAND + SHIFT + V`.

> [!NOTE]
> **Why "LTS"?** LTS means _Long-Term Support_. Django 5.2 LTS receives security fixes until April 2028, so the steps in this chapter will keep working for a long time.

### Step 3: Activating Scripts in Windows

**macOS and Linux users can skip this step.**

On Windows, the integrated terminal in VS Code is a _PowerShell_ terminal. Chances are very good that the first time you try to turn on a virtual environment, PowerShell will refuse and show an error message like this one:

<pre class="console">
.venv\Scripts\Activate.ps1 cannot be loaded because running scripts is disabled on this system.
For more information, see about_Execution_Policies at https://go.microsoft.com/fwlink/?LinkID=135170.
    + CategoryInfo          : SecurityError: (:) [], PSSecurityException
    + FullyQualifiedErrorId : UnauthorizedAccess
</pre>

The fix is one command, and you do **not** need to be an administrator to run it, because it only changes the setting for **your** user account. In the VS Code terminal (View > Terminal) type:

<pre class="console">
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
</pre>

Hit <mark>Enter/Return</mark>

> [!NOTE]
> **Note:** Sometimes we will give you the command <mark>Hit Enter/Return</mark> but most of the time when this step is required we will assume that you understand that this action must be done.

If PowerShell asks you to confirm the change, type <mark>Y</mark> and hit <mark>Enter/Return</mark>. You should be all set to go!

**What If That Did Not Work?** Close VS Code completely, open it again, and try once more. If your computer is managed by a school or a business, a policy may block this setting.

> [!NOTE]
> **Note:**
> If this is a text used in a classroom setting or online setting where you have an instructor, contact your instructor and let them know the nature of the problem you are having.

If you are using a machine that is not yours and you are not an administrator on this machine, contact the owner of the machine and see what solutions they can generate for you.

### Step 4: Create A Virtual Environment

Think of a virtual environment as a _bubble_. The software we will install into this environment will only impact things _inside the bubble_. It will not impact your software or files system wide. This is a way of detaching software from your computer system that might cause conflicts.

Developers also use virtual environments because they may have multiple sites to work on at any given time. Not all sites use the latest software. One site might use Django 5.2, while another might use Django 4.2. This is where a virtual environment comes into _its own_ and proves very useful.

![Virtual Environment visualized as a bubble](images/venv_bubble.png)

_A virtual environment can be illustrated as a bubble where the software that you install in this bubble only affects items in that bubble and not your entire system._

First make sure the terminal is **inside** the `project_2` folder. Type `pwd` (print working directory). The last part of the path should be `project_2`. If it is not, use the `cd` command to move into the project folder.

##### Windows (PowerShell in VS Code)

<pre class="console">
py -3.13 -m venv .venv
</pre>

##### macOS And Linux Terminal Commands

<pre class="console">
python3.13 -m venv .venv
</pre>

`.venv` is the name of the virtual environment that we are creating. We precede the name with a period `.` This is very common. Any file or folder on macOS and Linux that begins with a period is called a _hidden file._ You will be able to see this folder in VS Code, but unless you have _"show hidden files"_ activated on your operating system, `.venv` won't be visible from your file explorer or finder application.

`-m` stands for module.

`venv` is the module that we are running in this one line of code that allows us to create the virtual environment we are calling `.venv`.

`-3.13` (Windows) and `python3.13` (macOS) make sure the bubble is built with Python 3.13, the same version PythonAnywhere will use in Lesson 6.

### Step 5: Activating the Virtual Environment

Activation of the virtual environment differs by operating system. Make sure you are still in the `project_2` folder.

* Windows (PowerShell): `.venv\Scripts\Activate.ps1`
* Windows (Command Prompt): `.venv\Scripts\activate.bat`
* macOS/Linux: `source .venv/bin/activate`

After activation, you will see the `(.venv)` prefixed in your terminal command prompt. This indicates that the environment is active.

> [!NOTE]
> **Note:** A really cool feature of activating and working in a virtual environment is that now all our commands will be the same. It no longer matters which operating system you are using. Windows, macOS, or Linux, the `python` and `pip` commands from this point on will be the same, because they now point to the Python **inside** the bubble.

> [!TIP]
> **Checkpoint:** With `(.venv)` showing, type `python --version`. You should see `Python 3.13.x`. If you see a different version, deactivate, delete the `.venv` folder, and repeat Step 4.

> [!TIP]
> **VS Code tip:** Press `CTRL + SHIFT + P` (`COMMAND + SHIFT + P` on macOS), type **Python: Select Interpreter**, and choose the one that shows `.venv`. Now every new terminal you open in this folder will turn the bubble on for you.

#### Deactivating the Virtual Environment

To exit a virtual environment, type:

<pre class="console">
(.venv) $ deactivate
</pre>

Practice the activation and deactivation steps until you understand them naturally. You will be doing this often! **Every time you come back to this project, activate the virtual environment first.**

### Step 6: Upgrade Pip / Install Django

Now that the virtual environment is activated (and if it is not, then activate it now), we just want to make sure we have the latest install of `pip`, Python's package installation manager. In your integrated terminal type in the following:

<pre class="console">
(.venv) $ python -m pip install --upgrade pip
</pre>

And let the program do the update process. You may or may not have the latest version. This is just a _check and see_ maneuver.

Once the installation has completed, perform the next installation. We want to install **Django 5.2**, since these lessons were tested with this version. The quotation marks matter; keep them.

<pre class="console">
(.venv) $ pip install "django==5.2.*"
</pre>

The `5.2.*` part tells pip: _"give me the newest 5.2 release, which has all the latest security fixes, but do not jump to a newer major version."_ The output you get may look something like this..

<pre class="console">
(.venv) $ pip install "django==5.2.*"
Collecting django==5.2.*
  Downloading django-5.2.19-py3-none-any.whl.metadata (4.1 kB)
--- snip ---
Successfully installed asgiref-3.x django-5.2.19 sqlparse-0.5.x
</pre>

> [!TIP]
> **Checkpoint:** Type `python -m django --version`. You should see `5.2.` followed by a number.

## Step 7: Creating The Project Folder

Now it's time to create the project folder. Don't confuse this with the root folder. The project folder is going to hold some special files that are relevant for the entire project, such as the project's settings and its main list of URLs.

I have decided to name this folder: `prayer_journal`. Here is the command you want to type in the integrated terminal.

<pre class="console">
(.venv) $ django-admin startproject prayer_journal .
</pre>

> [!NOTE]
> **Note:** We include the period `.` at the end of the command for a reason. This is considered _best practice_. Why? If we had not used the period then Django would have created another folder with our project files in that folder. By using the period `.` our starter files are included in the current directory. This is more desirable. **Do not forget the period!**

Several things have happened when you typed in this command.

1. The `prayer_journal` folder was created.
2. `manage.py` (A VERY important file!) was created right inside `project_2`.

Next, type in the command..

<pre class="console">
(.venv) $ ls prayer_journal
</pre>

Hit `Enter/Return` and you will see the files contained in our new project folder.

<pre class="console">
(.venv) $ ls prayer_journal
__init__.py     asgi.py         settings.py     urls.py         wsgi.py
</pre>

The two files we WILL work with in this folder are: `settings.py` and `urls.py`. We will not do anything with the other files. These files are not _useless_, they are just beyond the scope of this text lesson.

## Step 8: Creating The Database

Now it's time to create a database. A database is a file that is structured much like a table or a spreadsheet that holds data relevant to our site. Django projects begin, by default, with a database engine known as SQLite. This database is created with the following command.

> [!NOTE]
> **Note:** Make sure your virtual environment is activated, and that you are in the `project_2` folder (the folder that contains `manage.py`)!

<pre class="console">
(.venv) $ python manage.py migrate
</pre>

Several things to talk about here. First, why did we use **`python`** and not `py` or `python3`? The answer is pretty simple. Once your virtual environment is active, the `python` command runs the Python that lives **inside** the `.venv` bubble, the same one Django was installed into. This is true in Windows, macOS, and Linux.

**`manage.py`** is a command-line utility that lets you interact with this Django project in various ways. You can read all the details about manage.py in [Django-admin and manage.py](https://docs.djangoproject.com/en/5.2/ref/django-admin/). **Every** `python manage.py ...` command must be typed from the folder that contains `manage.py`.

The **`migrate`** keyword is a command. Running this command for the first time makes sure that the database is created and matches our project's settings. We will use this command in the future, but when we do, it will be to update our database for new features / updates we are building into our project.

Our database is now created. God Himself has His own _type_ of database. Did you know that? - _"But the very hairs of your head are all numbered."_ (Matthew 10:30, NKJV)

The final output you should see after you type this command is..

<pre class="console">
  Applying sessions.0001_initial... OK
</pre>

If you type: `(.venv) $ ls` you should see these items. One of these items will be the SQLite database, `db.sqlite3`. (`.venv` is hidden on macOS/Linux, so use `ls -a` to see it there.)

<pre class="console">
db.sqlite3  manage.py  prayer_journal  spec.md
</pre>

## Step 9: Running The Development Server

At this point, Django has created a default page that will load into our browser if we run our development server. Your computer will be that server! To activate the development server type in the following command..

<pre class="console">
(.venv) $ python manage.py runserver
</pre>

You will get output like the following.

<pre class="console">
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
November 22, 2026 - 19:12:21
Django version 5.2.19, using settings 'prayer_journal.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.

WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/5.2/howto/deployment/
</pre>

Don't let that `WARNING` scare you. It is just reminding us that `runserver` is for building the site on our own computer. In Lesson 6 we will use a real server.

The server is now running. Open your default web-browser and in the URL section at the top, type in the following URL: `localhost:8000`

You will get a page that looks something like the following. (Yours will say Django 5.2.)

![Django Splash Page](images/django_splash.png)

> [!NOTE]
> **Note:** Some users might get the following error message: "That port is already in use." If this is you, then try the following command.
>
> `python manage.py runserver 8001`
>
> Then type in: `localhost:8001` in your browser window.

### Automatic Server Reloads

The development server automatically reloads Python code for each request as needed. You don't need to restart the server for code changes to take effect. If you edit a Python file and then save your work, you will notice the reload in the terminal window. _However, some actions like **adding new files or folders** (for example a new `templates` folder or a new app) don't always trigger a restart, so you will have to restart the server in these cases._

### Quitting The Server

To stop the server, type `CTRL + C` in your integrated terminal. (Yes, `CTRL` on macOS too.)

> [!TIP]
> **Two terminals make life easier.** Leave the server running in one terminal, and click the **+** in VS Code's terminal panel to open a second terminal for commands like `makemigrations`. Remember to activate `.venv` in the new terminal too.

## Step 10: Creating An App

When Django was created, the focus of the development team was that Django would work by creating a group of _apps_. We will have two apps when our project is finished. The first app will control all the journal logic. The second and last app will control the user accounts for our site.

The key difference between a project and an app is that an app _"does things"_ while a project holds the configuration settings and the collection of apps that make up the site. A project can contain multiple apps, and the same app can be used in more than one project. We have already named the project `prayer_journal`. The app that we are going to create is just called `journal`. Remember this and try not to confuse the two.

`prayer_journal` is the project folder that contains `settings.py` and `urls.py`, while `journal`, (the actual app) will contain the files relevant to getting our journal items (models, views, and templates) up and working for our site.

To begin the app, stop the server (`CTRL + C`) or use your second terminal, and type in the following command..

<pre class="console">
(.venv) $ python manage.py startapp journal
</pre>

Now let's see what we just created. The `journal` app looks just like a folder. It is a folder! But it is a folder that contains certain Python files that we are going to get very familiar with. If you type in the following command..

<pre class="console">
(.venv) $ ls journal
</pre>

You should see the following files.

<pre class="console">
__init__.py     admin.py        apps.py         migrations      models.py       tests.py        views.py
</pre>

> [!NOTE]
> **Note:** Notice what is **not** there. Django does **not** create a `urls.py` file or a `templates` folder inside a new app. We will create both of those by hand later in this lesson.

### Making Models

A Django model is a blueprint for how objects are going to behave and what variables (attributes) the objects will have. Does this sound familiar? It's the same basic definition of a class. This means that we will use Python classes to create our models. There are two models we are interested in creating. One is a model that describes a topic. The other is a model that describes an entry.

Open the `models.py` file contained in the `journal` app. Then, enter the following code into the file.

#### Journal models

```python
# --- project_2/journal/models.py ---
from django.db import models

# The classes Topic and Entry are all NEW !
class Topic(models.Model):
    """A topic the user wants to pray about."""
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Return a string representation of the model."""
        return self.text


class Entry(models.Model):
    """A specific entry to pray about."""
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'entries'

    def __str__(self):
        """Return a string representation of the model."""
        if len(self.text) > 50:
            # If the entry is long, we only need to see the first
            # 50 characters of it.
            return f"{self.text[:50]}..."
        return self.text
```

Ah yes. The ForeignKey. A foreign key is a way to create a one-to-many relationship. We will want the ability to have many entries for each topic we create.

A `ForeignKey` links each entry to a single topic, allowing multiple entries per topic.

What is `models.CASCADE`? In short, `models.CASCADE` ensures that if a topic is deleted all its entries are deleted too.

The `Meta` class inside `Entry` is a place for extra settings about the model. Here it tells Django that the plural of "entry" is "entries" (otherwise the admin site would say "Entrys"). This is a useful way to make objects more human readable.

### Activating Our App

Now once we have our app created we have to enlist our new app as an _installed application_ so that Django knows that it is there to be used. First, we open the `settings.py` file found in the `prayer_journal` project folder. Find the section of this file where a Python list named `INSTALLED_APPS` is found, and add in the following..

```python
# --- project_2/prayer_journal/settings.py
# --- snip ---
INSTALLED_APPS = [
    # My apps:
    'journal',  # NEW ! Add this above the default apps

    # Default Django apps:
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]
# --- snip ---
```

Here, in this file, we create our own personal _"app group"_ named `# My apps`. This is a good organization strategy to help keep things manageable if we need to add new apps or remove old ones in the future. **Watch the commas.** Every item in the list ends with a comma.

### The Make Migrations Command

Now that we have enlisted our app and developed our models, we now need to tell Django to _construct a way_ for our database to integrate our models. The command we will use is `makemigrations`. In the terminal window run the following command.

<pre class="console">
(.venv) $ python manage.py makemigrations journal
Migrations for 'journal':
  journal/migrations/0001_initial.py
    + Create model Topic
    + Create model Entry
</pre>

Whenever you use the `makemigrations` command, a file is created based upon model changes. The `migrate` command will then apply these changes so that our database model is consistent with the changes.

### The Migrate Command

Now that Django has created _a way_ that our models can be integrated into our project, we apply these migrations so that Django modifies the database to include these new models.

<pre class="console">
(.venv) $ python manage.py migrate
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, journal, sessions
Running migrations:
  Applying journal.0001_initial... OK
</pre>

The last line here is the most important where it says, `OK`. You will always want to verify that the migration process was successful.

So, before we move on, here is the summary of what you will need to do **every time** you change a model in `models.py`.

1. `python manage.py makemigrations` - constructs a way to integrate the modifications to the database.
2. `python manage.py migrate` - apply these changes into the database.

## Step 11: The Default Admin Site

Django comes with a default administrator site built into your project. Before you can use this part of your application however, you must create a superuser account. Make sure to use strong passwords when you create any administrator account. Once a malicious user gets access to your admin privileges, you have lost your site to their mercy. If they have any.

### Create A Superuser Account

A **superuser account** is an account that has all privileges and abilities to edit, create, or delete items from the site. Even to delete the entire site itself.

The `username` and `password` items are a **MUST** when you create the superuser account. Any other information like `email` is optional. A good administrator always uses a **strong** password. When you type the password, it will look like the keyboard is doing nothing. This is on **purpose**. The terminal is hiding how many characters you are typing in case someone is looking over your shoulder.

<pre class="console">
(.venv) $ python manage.py createsuperuser
Username (leave blank to use 'default-username'): pj_admin
Email address:
Password:
Password (again):
Superuser created successfully.
(.venv) $
</pre>

_The terminal will not show how many characters you are typing when you type in your password._

> [!IMPORTANT]
> **Write down your superuser username and password** somewhere safe. You will need them again in Lesson 4, and Django cannot show you the password later. (If you ever forget it, run `python manage.py changepassword pj_admin`.)

### Register Models With Admin Site

Ok, we have done a lot here. We have created our models, we have migrated those models into our database, and we have created a superuser account. Next, before we can finally work with our models on the admin site, we need to _register_ them with the admin site so that it knows the models are there. Doing this is very simple. Open the `project_2/journal/admin.py` file and edit the file in the following way.

```python
# -- project_2/journal/admin.py
from django.contrib import admin

from .models import Topic, Entry  # NEW !

admin.site.register(Topic)  # NEW !
admin.site.register(Entry)  # NEW !
```

:floppy_disk: Save all your work. We are now ready to head into the admin site.

### Accessing The Administrator Site

Begin running the server in the terminal window.

<pre class="console">
(.venv) $ python manage.py runserver
</pre>

Open your web-browser and type in the following url: `localhost:8000/admin`

You will see the following image appear on the admin page.

![django admin login](images/django_admin_login_page.png)

Type in the login credentials of the superuser account you created earlier. Next, you will go to the default Django admin site and you will see something like the following image.

![django admin create topics entries](images/django_admin_create_topics_entries.png)

_Do not worry if you don't see any topic or entry values under the **Recent Actions** section. The image above was taken after I created a topic and a corresponding entry._

#### Adding Topics And Entries

Now click on the `+ Add` button for Topics and add in the following topic `Django Project`. Then hit the save button.

![django add first topic](images/django_add_first_topic.png)

You can add as many topics as you would like at this point. Next, click on the `+ Add` button for Entries and add in the following entry. Make sure to select `Django Project` as the topic the entry belongs to. Enter the following text and then hit the save button.

![django add first entry](images/django_add_first_entry.png)

**Entry Text:**
I really hope that I can finish this project and learn a lot while working on it. Please help me Father in heaven to do the best I can and if I can use something I learn here to glorify You, then help me to learn as much as I can! In Jesus' name, the name You love. Amen.

Now go ahead and practice with creating any new topics and corresponding entries as you would like.

> [!TIP]
> **Checkpoint:** You can log in at `localhost:8000/admin`, and you see **Entries** and **Topics** under **JOURNAL**, with at least one topic and one entry saved.

## Step 12: Making Our Home Page

When developing our web app we are going to follow these prescribed steps again and again.

1. Create the URL
2. Create the View
3. Create the Template

Let's try to explain what each of these steps mean. Here is the step by step process drawn with text:

<pre class="console">
 Browser asks for a page:  localhost:8000/topics/
        |
        v
 1. URL      (urls.py)    "Which view handles this address?"
        |
        v
 2. VIEW     (views.py)   "Get the data from the database and hand it to the template."
        |
        v
 3. TEMPLATE (.html)      "Here is the skeleton of the page. Fill in the blanks."
        |
        v
 The finished HTML page (the response) goes back to the browser.
</pre>

_In Django, the URL-View-Template step method is followed to create a structured, modular, and maintainable web application._

### URL, View, Template Overview

1. **URL (URLconf):**
Purpose: Maps incoming requests to specific views based on the URL pattern.
Why: Defines the entry point for user requests, routing them to the appropriate view function. Think of it this way. If you need a contractor, you look up where that contractor is located, whether it is a physical address, a phone number or a website, and then you use that address to contact them. This is what the URLs do. They point to the correct View that is needed to build our page.

2. **View:**
Purpose: Contains the logic that processes the request, interacts with models (database), and prepares data for display.
Why: The View is the function that gets the job done. It fetches or changes data (for example, asking the database for all our topics) and passes it to a template, keeping logic separate from presentation.

3. **Template:**
Purpose: Defines the HTML structure and presentation, filling in the data provided by the view.
Why: The Template is the skeleton of the page. Templates are about structure, not content. The View comes to the Template and uses all the resources given to it to give the template actual content, like putting muscles and skin onto a skeleton. Templates use Django's template language to insert dynamic content (e.g., `{{ variable }}`).

### Mapping A URL

When our page loads into a web-browser, we want it to then default to our `journal` app. First open the `urls.py` file in the `prayer_journal` project folder. Here is what it will currently look like (I removed the long comment at the top).

```python
# --- project_2/prayer_journal/urls.py
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]
```

Notice the list called `urlpatterns`. We are first going to change the import statement, and then add in a new path that will send the browser to the `root` or `home-page` or `index-page` of our site. Here are the changes you need to make.

```python
# --- project_2/prayer_journal/urls.py
from django.contrib import admin
from django.urls import path, include  # NEW include function!

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('journal.urls')),  # NEW !
]
```

The `include` function is part of the `django.urls` module. We are telling Django that `''` (an empty path, the homepage) and everything after it should be handed over to the `journal/urls.py` file. Which we have not yet created, but now we will!

#### A New URLs File In The Journal App

In VS Code's explorer pane, right-click the `journal` app folder and create a new file named `urls.py`. This file is different from the one we just looked at because it is not in the `prayer_journal` project folder, but now it is a new file in the `journal` app folder.

Add in the following code block into our new `journal/urls.py` file.

```python
# --- project_2/journal/urls.py ---
# Create this new file in the journal app folder.
# All this content is NEW !
"""Defines URL patterns for the journal app."""
from django.urls import path

from . import views

app_name = 'journal'
urlpatterns = [
    # Home page
    path('', views.index, name='index'),
]
```

We have two imports here. The first simply imports the `path` function from the `django.urls` module. The second imports the `views.py` file from our `journal` app. This is the file where we will write our views. Remember, the view is the function that handles building the page/template and filling it with meaningful content.

The import statement `from . import views` might look new to you. What does the `.` mean? In Python terms the `.` simply means: _"look in the same folder / package that this urls.py file is in for the views.py file."_

Next, `app_name = 'journal'` gives this app's URLs a _namespace_. That is why, later, we will write names like `'journal:index'` in our templates and views.

Finally in our `urlpatterns` list we add in our homepage url. The path is `''` (default), the function we are going to look for in `views.py` is named `index`, and the name of this URL is `'index'`. :floppy_disk: Save all your work and then open the `journal/views.py` file.

> [!NOTE]
> **Note:** At this stage, if your server was running and you saved your url files, you should be getting an error (something like `AttributeError: module 'journal.views' has no attribute 'index'`). This is normal at this point. The URLs are pointing to a view that does not yet exist. We are going to create the view next. The server will not begin working again until we have our URL, View, and Template completed for this part of our site.

### Writing a View

Next, open the `project_2/journal/views.py` file and add in the following code content.

```python
# --- project_2/journal/views.py
from django.shortcuts import render

from .models import Topic  # NEW ! (We will use Topic very soon.)


def index(request):  # NEW !
    """The home page for the journal app."""  # NEW !
    return render(request, 'journal/index.html')  # NEW !
```

Our home page is going to be pretty _bare bones_ at this point so there is not much for the `index()` view/function to do. Just render/display the page.

Web-browsers work by sending `requests` to servers. A `request` is a packet or _container_ that contains data/information. What is all the information? Well it really depends upon the request being made, but information like the IP Address of the computer making the request, if the request is asking for information (GET), or if it is providing information (POST) to another machine, and many other possible data points. I will not unpack the request packet for you here. It will slow us down tremendously.

Here is a link you can go to to begin studying http requests on your own: [https://www.w3schools.com/Tags/ref_httpmethods.asp](https://www.w3schools.com/Tags/ref_httpmethods.asp)

For the time being, think of a request as a briefcase that contains information that the server needs to know. The purpose of the view is to take the request and then provide the correct _http response_ back to the browser.

`'journal/index.html'` is the template that we are going to create next. Many times the homepage of a site is named `index.html`. Remember, the template is the same (in our case) as the html file. HTML files are about structure, not content. The view is going to provide more of the content later.

### Writing A Template

Now, by default Django looks inside a folder named `templates` inside each app you create in your Django site. There is a way to override this, and many Django developers do. We however are going to go with the default settings here, so, in the `journal` app folder, create a folder named `templates`, and inside **that** folder create another folder named `journal`. Inside this new `templates/journal` folder, create a file named `index.html`. The folder structure should look like this.

<pre class="console">
project_2/
└── journal/
    ├── migrations/
    ├── templates/          # NEW !
    │   └── journal/        # NEW !  (same name as the app)
    │       └── index.html  # NEW !
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    └── views.py
</pre>

> [!NOTE]
> **Why `templates/journal/` and not just `templates/`?** When Django looks for `'journal/index.html'`, it searches every app's `templates` folder. The extra `journal` folder keeps our templates from colliding with templates from other apps that use the same file name (we will have two apps soon). The spelling must be exactly `templates` (plural, all lowercase).

Once this is done, open the `index.html` file in your IDE.

#### Creating The Homepage Template

> [!NOTE]
> **Note:** `<!-- html comment -->` this is how you provide a comment in HTML.

Add the following HTML script to the file and then save all your work.

```html
<!-- project_2/journal/templates/journal/index.html -->
<h1>My Prayer Journal</h1>

<p>Welcome to your prayer journal. Here you can keep track of your prayers and the answers you receive.</p>
```

:floppy_disk: Save all your work in each file and then run the server with the `(.venv) $ python manage.py runserver` command. (If the server was already running, stop it with `CTRL + C` and start it again, since we added a new folder.)

Open your browser and navigate to the following url: `localhost:8000`. You should get the following page.

![django our first homepage](images/django_our_homepage.png)

Here is our own home page! `localhost:8000` will no longer show us the default page with the Django rocket on it. Let's review what we have done.

1. Pointed the `prayer_journal/urls.py` file to the app `journal/urls.py` file with `include()`.
2. In the `journal/urls.py` file we pointed the homepage address to the `index` function/view in the `views.py` file so that the browser gets the correct view to build the page.
3. In `views.py` we have told the view to render/draw the template located at `journal/index.html`.

We are going to follow this same pattern of URL -> VIEW -> TEMPLATE creation throughout these lessons. As you practice more and more with this pattern, the process of site development with Django will begin to come together for you. This part of the learning process is called _synthesis_. This is when concepts begin to connect together in the mind and remain more permanent in our thinking.

## Step 13: Making Things Static

Websites serve not only html content, but JavaScript, CSS, and image files as well. We refer to these types of files as _static_. It is good practice to have these items at a common root source in our project. This is what we are going to do next so that we can display a simple image on our homepage that will serve as a link to the home/root page of our online app.

**First, create the folders.** In the `project_2` root folder (the same folder that holds `manage.py`), create a folder named `static`, inside it a folder named `resources`, and inside that a folder named `images`. The file tree should look, roughly, like the following.

![new static folder](images/static_resources_images_folder.png)

Next follow the link below and download all the image files located there. Make sure you place these files into the `static/resources/images` folder.

[Click Here!: Django Project Image Files](project_images/)

> [!TIP]
> **Create Your Own Favicon!** To learn how to create your own _favicon_ check out the following link: [Favicon.io](https://favicon.io/)

**Second, tell Django about the folder.** Open the `project_2/prayer_journal/settings.py` file and scroll to the section that has the `STATIC_URL` variable. Change the content, if you need to, to have the following lines.

```python
# project_2/prayer_journal/settings.py
# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

# STATIC_URL is the beginning of the web address for every static file,
# for example: localhost:8000/static/resources/images/journal.png
STATIC_URL = 'static/'

# STATICFILES_DIRS is a list of extra folders (outside of the apps)
# where Django should look for static files. This is our project-wide
# folder for shared assets like global CSS and images.
STATICFILES_DIRS = [BASE_DIR / 'static']  # NEW !
```

> [!NOTE]
> **Note**: Django automatically looks for static files in each app's `static/` directory (e.g., `journal/static/`), so you don't need to list those in `STATICFILES_DIRS`.
>
> While `DEBUG = True`, the development server serves static files for you automatically. A live server does not. In Lessons 5 and 6 we will use the `collectstatic` command and PythonAnywhere's static files setting to handle this.

Ok, we are done with `settings.py` for now. :floppy_disk: Save and close the file.

> [!TIP]
> **Checkpoint:** With the server running, visit `localhost:8000/static/resources/images/journal.png`. You should see the small "PJ" image. If you get "Page not found", check the folder names and spelling.

We will use these images soon, but these steps were important to get things ready when that phase comes.

## Step 14: Creating Even More Pages

At this stage we have developed a home page for our app. Now it is time to begin building more pages. We will build a page that will display all of our prayer topics and a page that displays all the prayer entries for a given topic.

Do you remember the order or sequence that we will follow to do this? First we specify a URL pattern, then we write a view function, and finally we write the template for the page.

Before we do this, we are going to create a _base template_. The base template will hold elements of our page that need to be displayed repeatedly on each page we visit. We will create a `base.html` file in the `project_2/journal/templates/journal` folder. This is the same folder that holds the `index.html` file.

### The Django Template Language

A Django **template** is simply a text file (for us, an HTML file) with some special Django markers mixed in. When a view renders the template, Django replaces those markers with real data.

There are three kinds of markers we will use:

**Variables** have the `{{ variable }}` format. Django replaces them with a value, like `{{ topic.text }}`.

**Tags** have the `{% tag %}` format. Tags control the logic of the template, such as a `for` loop or an `if` statement. That is how you find them in a template.

**Filters** change how a variable is displayed. A filter would look something like this: **`{{ topic.text|upper }}`**, which shows the topic's text in uppercase letters. The `|` symbol is called a **pipe**.

Below is a small example that illustrates a few basics. (This is example code only. You do not need to add it to your project.)

```django
{# This is a Django template comment. It never shows up on the page. #}
{% extends "journal/base.html" %}

{% block content %}
<h1>{{ page_title }}</h1>

{% for topic in topics %}
    <h2>{{ topic.text|upper }}</h2>
{% endfor %}
{% endblock content %}
```

To learn more, read the official [Django template language overview](https://docs.djangoproject.com/en/5.2/ref/templates/language/).

### What Is Template Inheritance?

The most powerful part of Django's template engine is **template inheritance**. Template inheritance lets you build one base *"skeleton"* template that holds all the common pieces of your site and marks **blocks** that each child template can fill in.

We will begin by creating such a _skeleton_ template named `base.html` that contains the image logo for our site with a link that takes the user back to the homepage when they click on the image.

### The Parent Template

Create a new file named `base.html` in the `journal/templates/journal` folder. Here is the content of that file.

```html
<!-- project_2/journal/templates/journal/base.html All this script is NEW ! -->
{% load static %}
<p>
    <a href="{% url 'journal:index' %}">
        <img src="{% static 'resources/images/journal.png' %}" alt="My Prayer Journal"/>
    </a>
</p>
{% block content %}{% endblock content %}
```

`{% load static %}` turns on the `{% static %}` tag for this template. `{% static 'resources/images/journal.png' %}` builds the address of our image using `STATIC_URL`, and `{% url 'journal:index' %}` builds the address of the URL named `index` in the `journal` app. Because we use names instead of typing addresses by hand, we can change an address in `urls.py` later and every link will still work. All good things come to those who wait. &#128515;

### The Child Template

Now we are going to edit our `index.html` file to include (extend) the `base.html` file into itself. We will do this for all pages that we access on our site. Modify the `index.html` in the following way.

```html
<!-- project_2/journal/templates/journal/index.html - Add in the new content. -->
{% extends "journal/base.html" %}  <!-- NEW ! -->

{% block content %}  <!-- NEW ! -->
<h1>My Prayer Journal</h1>

<p>Welcome to your prayer journal. Here you can keep track of your prayers and the answers you receive.</p>
{% endblock content %}  <!-- NEW ! -->
```

> [!IMPORTANT]
> `{% extends %}` must be the **very first** template tag in a child template. Anything you put outside of a `{% block %}` in a child template is ignored.

:floppy_disk: Save all your work and then run the server again if you need to see the changes you have made. In your browser type in the url: `localhost:8000` and hit Enter/Return on your keyboard. You should now see the small "PJ" logo above your heading.

### The Topics Page

Now it is time to create a page that lists all the topics we have added into our prayer journal. Remember the order/sequence of how we add new content into our web application? URL Pattern, View, Template. Let's do this now.

#### The URL Pattern First

Go to the `project_2/journal/urls.py` file. Here we are going to type in a new path that will take us to the topics view. (Not created yet, but we will create it soon.)

```python
# project_2/journal/urls.py
# --- snip ---
urlpatterns = [
    # Home page
    path('', views.index, name='index'),
    # A page that lists all our prayer topics
    path('topics/', views.topics, name='topics'),  # NEW !
]
```

#### The View Second

Now it is time to create the view. Remember that a view is just a Python function. It takes a request, puts the data into the template and returns a response.

```python
# project_2/journal/views.py
# --- snip ---
# This view is NEW ! - add this in after the index view.
def topics(request):
    """Show all topics."""
    topics = Topic.objects.order_by('date_added')
    context = {'topics': topics}
    return render(request, 'journal/topics.html', context)
```

<pre class="console">
   VIEW (views.py)  ===>  [ the S.S. context  {'topics': topics} ]  ===>  TEMPLATE (topics.html)
</pre>

A `context` is a Python dictionary that passes data from the view to the template. Think of `context` as a ship that is carrying passengers. In our case we have only one passenger, `topics`, which is a collection (a _QuerySet_) of `Topic` objects that are the prayer topics for our page. Inside the template, the dictionary **key** `'topics'` becomes the variable name `topics`.

#### The Template Third

Next, create a `topics.html` file in the `project_2/journal/templates/journal` folder.

```html
<!-- project_2/journal/templates/journal/topics.html -->
<!-- This html code is all NEW ! -->
{% extends 'journal/base.html' %}

{% block content %}

<p>Prayer Topics</p>

<ul>
    {% for topic in topics %}
        <li>{{ topic.text }}</li>
    {% empty %}
        <li>No prayer topics have been added yet.</li>
    {% endfor %}
</ul>

{% endblock content %}
```

And now we are beginning to see the usage of the Django template tag element. Recall that tags are surrounded with `{% %}` and variables are surrounded with `{{ }}`

The `for` loop here looks mostly like the Python `for` loop that we have learned from the beginning, but it does have some differences. First, you must surround the command with `{% %}`. Second, we provide a condition if the collection has no items. This is where `{% empty %}` comes in. Finally, we conclude a for block with the `{% endfor %}` tag. (There is no colon and no indenting rule like in Python.)

Next we are going to create a link at the top of our page that will direct us to the topics page. Open the `base.html` file and make the following modifications.

```html
<!-- project_2/journal/templates/journal/base.html -->
{% load static %}
<p>
    <a href="{% url 'journal:index' %}">
        <img src="{% static 'resources/images/journal.png' %}" alt="My Prayer Journal"/>
    </a>
    - <a href="{% url 'journal:topics' %}">Prayer Topics</a>  <!-- NEW ! -->
</p>
{% block content %}{% endblock content %}
```

:floppy_disk: Save all your work, run the server if you need to and now you will see a `Prayer Topics` link at the top of your page.

![new topics link](images/new_topics_link.png)

_Our new home page look._

When you click on this link, you are taken to the topics page.

![topics page](images/topics_page.png)

_Our new topics page look._

Next, we create a link on each topic so that we can view the entries for that topic.

### Individual Topics

We will be able to view individual topics and their respective entries when the user clicks on the specific topic they are interested in on the topics page. A really cool feature of Django is that you can also generate content _dynamically_. Since each topic has its own id number and each entry for that topic is related to that topic through a foreign key, we will now see how to use the topic id in our templates to generate dynamic content. You are now officially becoming a Django master... Sort of... :smirk:

#### The URL Pattern First Again

Same song, second verse, could be better, gonna get... even better. :smiley:

```python
# --- project_2/journal/urls.py
# --- snip ---
urlpatterns = [
    # Home page
    path('', views.index, name='index'),
    # Show A List of Topics
    path('topics/', views.topics, name='topics'),
    # A page for a specific topic
    path('topics/<int:topic_id>/', views.topic, name='topic'),  # NEW !
]
```

##### Explanation of int

`<int:topic_id>` is a placeholder in the URL pattern. It tells Django to expect a number (an integer) in that part of the URL and capture it.

For example, if a user types `topics/37/`, the `37` will be captured and sent to the view function as a variable named `topic_id`. This is how we will control which topic the user wants to view. The name inside the angle brackets (`topic_id`) must match the name of the view's parameter exactly.

#### The View Second Again

Time for the topic view! Don't confuse the `topic` view with the `topics` view. One is in the singular, the other is in the plural. We are creating the singular view now. First, update the first import line at the top of `views.py`:

```python
# project_2/journal/views.py
from django.shortcuts import render, get_object_or_404  # NEW get_object_or_404 !
```

Then add the new view at the bottom of the file.

```python
# project_2/journal/views.py
# This new view is all NEW ! add this after the topics view.
def topic(request, topic_id):
    """Show a single topic and all its entries."""
    topic = get_object_or_404(Topic, id=topic_id)

    # Get the entries associated with this topic, newest first.
    entries = topic.entry_set.order_by('-date_added')

    # Our context ship contains two passengers this time.
    context = {'topic': topic, 'entries': entries}
    return render(request, 'journal/topic.html', context)
```

`get_object_or_404()` looks up the topic with that id. If someone types an id that does not exist, like `topics/999/`, Django shows a polite "Page not found (404)" page instead of crashing with a server error.

`topic.entry_set` is a gift from the `ForeignKey`. Because each `Entry` points to a `Topic`, Django gives every topic an `entry_set` that holds all of its entries. The minus sign in `'-date_added'` means "newest first."

#### The Template Third Again

Time for the topic template. Create `topic.html` (singular!) in the `journal/templates/journal` folder. This is where we will see how to use the topic id to generate content dynamically.

```html
<!-- project_2/journal/templates/journal/topic.html - This content is all NEW ! -->
{% extends 'journal/base.html' %}

{% block content %}
<p>Prayer Topic: {{ topic.text }}</p>

<p>Entries</p>
<ul>
    {% for entry in entries %}
        <li>
            <p>{{ entry.date_added|date:'M d, Y H:i' }}</p>
            <p>{{ entry.text|linebreaks }}</p>
        </li>
    {% empty %}
        <li>No entries for this prayer topic have been added yet.</li>
    {% endfor %}
</ul>
{% endblock content %}
```

Notice that we loop over `entries`, the passenger our view sent, so the newest entries show first. The `date` filter formats the date (`M d, Y H:i` looks like `Feb 16, 2025 21:07`), and the `linebreaks` filter keeps the line breaks the user typed.

#### Linking to topics

Return to the `topics.html` file and make each topic listed a link. Open the file and perform the following modifications. The modification below is called a `<!-- NEW UPDATE ! -->`

Replace the original `<li>` line in the for loop with the new link.

```html
<!-- project_2/journal/templates/journal/topics.html -->
<!-- snip -->
    {% for topic in topics %}  <!-- old -->
        <li><a href="{% url 'journal:topic' topic.id %}">{{ topic.text }}</a></li>  <!-- NEW UPDATE ! -->
    {% empty %}  <!-- old -->
<!-- snip -->
```

`{% url 'journal:topic' topic.id %}` builds the address for the URL named `topic` and fills in the `<int:topic_id>` placeholder with this topic's id.

:floppy_disk: Save all your work and then run the server if you need to. Click on the topics link, and then click on any topic. The topics should now look like a link. Here is what you might get when you do this.

![topic with entries](images/topic_with_entries.png)

## Lesson Checkpoint

Before you move on to Lesson 2, make sure **all** of these work:

- [ ] `localhost:8000` shows the "PJ" logo, a **Prayer Topics** link, and "My Prayer Journal."
- [ ] `localhost:8000/topics/` lists your topics, and each one is a link.
- [ ] Clicking a topic shows its entries, newest first.
- [ ] `localhost:8000/topics/999/` shows "Page not found (404)" (not a crash).
- [ ] `localhost:8000/admin` still lets you log in as your superuser.

Your project should now look like this (the `.venv` folder and the `__pycache__` folders are not shown):

<pre class="console">
project_2/
├── db.sqlite3
├── manage.py
├── spec.md
├── journal/
│   ├── migrations/
│   │   └── 0001_initial.py
│   ├── templates/
│   │   └── journal/
│   │       ├── base.html
│   │       ├── index.html
│   │       ├── topic.html
│   │       └── topics.html
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── prayer_journal/
│   ├── settings.py
│   └── urls.py
└── static/
    └── resources/
        └── images/
            ├── journal.png
            └── (the other downloaded images)
</pre>

## Common Mistakes

> [!WARNING]
> **Common Mistakes (and how to fix them)**
>
> * **`No module named django`, or `django-admin` is "not recognized."** Your virtual environment is not active. Look for `(.venv)` at the start of the prompt. Activate it (Step 5) and try again.
> * **`python: can't open file '...manage.py': No such file or directory`.** You are in the wrong folder. `cd` into `project_2`, the folder that holds `manage.py`.
> * **You forgot the period in `startproject prayer_journal .`** You now have `project_2/prayer_journal/prayer_journal/` and `manage.py` is one folder too deep. The easiest fix: delete the outer `prayer_journal` folder and run the command again with the period.
> * **"running scripts is disabled on this system" (Windows).** Run the `Set-ExecutionPolicy ... -Scope CurrentUser` command from Step 3.
> * **`no such table: journal_topic`.** You changed `models.py` but did not run **both** `makemigrations` and `migrate`.
> * **`No changes detected` when you run `makemigrations`.** `'journal'` is missing from `INSTALLED_APPS`, or you did not save `models.py`.
> * **`TemplateDoesNotExist at /` ... `journal/index.html`.** The path must be exactly `journal/templates/journal/index.html`. Check for a missing inner `journal` folder, a misspelled `template` (no "s"), or a file accidentally named `index.html.txt`. Restart the server after creating new folders.
> * **`NoReverseMatch` ... `'journal' is not a registered namespace`.** `app_name = 'journal'` is missing from `journal/urls.py`, or the `include('journal.urls')` line is missing from `prayer_journal/urls.py`.
> * **`NoReverseMatch` ... `with arguments '('',)'`.** A `{% url 'journal:topic' topic.id %}` tag is being used where there is no `topic` variable. Check the spelling of the variable in your template.
> * **`AttributeError: module 'journal.views' has no attribute 'topics'`.** The name in `urls.py` (`views.topics`) does not match a function in `views.py`. Check spelling and singular/plural.
> * **The logo image is a broken picture.** `{% load static %}` is missing from `base.html`, the image is not in `static/resources/images/`, or `STATICFILES_DIRS` is misspelled.
> * **`staticfiles.W004 The directory ... in the STATICFILES_DIRS setting does not exist`.** Create the `static` folder in `project_2` (Step 13).
> * **"That port is already in use."** Another server is still running. Find that terminal and press `CTRL + C`, or use `python manage.py runserver 8001`.

## Beyond Python

To take your web development skills further, explore front-end technologies like HTML, CSS, and JavaScript. Visit [MDN Web Docs: Learn Web Development](https://developer.mozilla.org/en-US/docs/Learn_web_development) to dive into creating beautiful, interactive web pages. Start with the "Getting started" section to enhance your prayer journal's homepage with custom styles and features, without using Python.

## Challenge

Proverbs 4:7 (NKJV) - "Wisdom is the principal thing; Therefore get wisdom. And in all your getting, get understanding."

You've built a prayer journal to seek God's heart. Now, stretch your skills with these challenges, designed to deepen your craft and glorify Him through your work. Choose one or try all three!

> [!TIP]
> **Before you try a challenge, make a copy of your `project_2` folder** (for example `project_2_lesson1_done`). Lesson 2 assumes your project matches this lesson exactly.

### Backend Challenge: Prayer Status Feature

Track answered prayers to reflect God's faithfulness (Psalm 66:19). Add a `status` field to `Entry` for "Answered" or "Ongoing," and create a page at `/answered/` to list answered prayers.

**Tasks**:
1. In `journal/models.py`, add a `status` field with `choices` and a `default` to `Entry`.
2. Run `makemigrations` and `migrate`.
3. Use the admin site to change the status of a few entries.
4. Add a URL (`answered/`) and view in `journal/urls.py` and `views.py`.
5. Create `answered.html` to show answered entries.
6. Link to it from `base.html`.

**Hint**: Use `models.CharField(max_length=3, choices=[('ANS', 'Answered'), ('ONG', 'Ongoing')], default='ONG')`. Filter with `Entry.objects.filter(status='ANS')`. See [Django's choices docs](https://docs.djangoproject.com/en/5.2/ref/models/fields/#choices).

### Frontend Challenge: Custom Styling

Make your journal visually unique, like a crafted offering (Exodus 35:5). Style the site with your own CSS for a personal touch. (In Lesson 5 we will add Bootstrap.)

**Tasks**:
1. Create `static/css/custom.css`.
2. Load it in `base.html` with `{% static %}`.
3. Style the header, homepage, topics, and entries (e.g., colors, hover effects).
4. Test across pages.

**Hint**: Add `<link rel="stylesheet" href="{% static 'css/custom.css' %}">` in `base.html`. Use [MDN CSS styling basics](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics). Try [coolors.co](https://coolors.co/) for colors.

### Database Challenge: Topic Statistics

Reflect on your prayer journal's growth. On the home page, show how many prayer topics and how many prayer entries you have recorded so far.

**Tasks**:
1. In the `index` view, count the topics and entries and send both numbers to the template in a `context` dictionary.
2. In `index.html`, display a sentence like "You have 3 prayer topics and 7 entries."
3. Add a new entry in the admin site and refresh the home page to see the number change.

**Hint**: `Topic.objects.count()` and `Entry.objects.count()` each return a number. Remember to import `Entry` in `views.py`.

## Summary

In this lesson, you established the foundation for a Django-based prayer journal web application by setting up a structured project with folders, a Python 3.13 virtual environment, Django 5.2 LTS, and a specification sheet to guide development. You learned the difference between the `prayer_journal` project and the `journal` app, and you leveraged Django's core pattern of URLs for routing, views for logic, and templates for rendering HTML. By creating `Topic` and `Entry` models and applying migrations, you stored your data in an SQLite database, and by creating a superuser and registering the models, you managed that data through Django's admin site. Finally, you configured a project-wide `static` folder for images and used template inheritance to build a home page, a topics page, and a page for each topic with its entries.

**Projected Lesson Read Time: Relative to the student.**

&#169; 2025 LogosTeach - All Rights Reserved.
