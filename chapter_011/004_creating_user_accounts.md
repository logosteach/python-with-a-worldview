---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-11-22
chapter_number: 11
lesson_number: 4
lesson_title: Creating User Accounts
---

# Creating User Accounts

> [!NOTE]
> **Note:** Make sure to try each of these code snippets below on your own. Don't just read. Do! You will learn more from typing the code and making mistakes along the way than you will from just reading.

> [!IMPORTANT]
> **Updated Lesson (November 2026).** Tested with **Python 3.13** and **Django 5.2 LTS**. This lesson starts exactly where [Lesson 3](003_deletions_and_HTML_entities.md) ended. **Changes from the textbook:** the "A Possible Problem / Custom User Creation Form" section has been removed because it crashes on Django 5.2 (the plain `UserCreationForm` already does the right thing), every view now checks who owns the data, and the migration step has been corrected. If the textbook and this page disagree, follow this page.

## Lesson Outline

- [Creating User Accounts](#creating-user-accounts)
  - [Lesson Outline](#lesson-outline)
  - [Introduction](#introduction)
  - [What You Will Build In This Lesson](#what-you-will-build-in-this-lesson)
  - [Part 1: Logging In and Out](#part-1-logging-in-and-out)
    - [Step 1: The Accounts App](#step-1-the-accounts-app)
    - [Step 2: Install the new app](#step-2-install-the-new-app)
    - [Step 3: Account URLs must now be added](#step-3-account-urls-must-now-be-added)
    - [Step 4: The Default Login View](#step-4-the-default-login-view)
    - [Step 5: The Login Template](#step-5-the-login-template)
    - [Step 6: Login and logout redirection](#step-6-login-and-logout-redirection)
    - [Step 7: Adding in the log in link](#step-7-adding-in-the-log-in-link)
    - [Step 8: Using the default Django log in page](#step-8-using-the-default-django-log-in-page)
    - [Step 9: Time to log out](#step-9-time-to-log-out)
  - [Part 2: Registering New Users](#part-2-registering-new-users)
    - [Step 10: A user registration URL](#step-10-a-user-registration-url)
    - [Step 11: The Register View Function](#step-11-the-register-view-function)
    - [Step 12: The Register Template](#step-12-the-register-template)
    - [Step 13: Linking to the Registration Page](#step-13-linking-to-the-registration-page)
  - [Part 3: Making Data Private](#part-3-making-data-private)
    - [Step 14: Restricting Access with login\_required](#step-14-restricting-access-with-login_required)
    - [Step 15: Topic Data Privatization](#step-15-topic-data-privatization)
    - [Step 16: Migrating the database](#step-16-migrating-the-database)
    - [Step 17: Showing Only Your Own Topics](#step-17-showing-only-your-own-topics)
    - [Step 18: Connecting New Topics with the Current User](#step-18-connecting-new-topics-with-the-current-user)
    - [Step 19: Closing the Backdoors](#step-19-closing-the-backdoors)
  - [Lesson Checkpoint](#lesson-checkpoint)
  - [Common Mistakes](#common-mistakes)
  - [Beyond Python](#beyond-python)
  - [Challenge](#challenge)
  - [Summary](#summary)

## Introduction

Romans 8:38-39 (NKJV) - "For I am persuaded that neither death nor life, nor angels nor principalities nor powers, nor things present nor things to come, nor height nor depth, nor any other created thing, shall be able to separate us from the love of God which is in Christ Jesus our Lord."

Anyone who trusts in Christ Jesus for their salvation is completely secure in Christ. Nothing can touch her, nothing can touch him. They are secure. The intercession Christ makes for us before the throne (Romans 8:34) is always heard, and that intercession is strong my friend. Security is also a very relevant concept for preserving a user's private information.

In this lesson we are going to set up a user registration and authorization system so that new users can create their own account on your site, keep their data separate and private from other users, and log in to and out of the web application whenever they wish to. This will require us to modify the `Topic` model slightly so that it also contains user data that is specific to a certain user. Next we will need to protect our views so that only users who are logged in can view these pages, then finally we will add a final layer of protection to our pages so that un-authenticated users cannot access pages or actions through a _backdoor_ of some kind that we did not plan for. <mark>A **backdoor** refers to unauthorized access to pages or actions, such as entering a URL directly to bypass login.</mark>

By the end, your app will securely manage user accounts, ensuring each prayer journal feels personal and protected. Let's begin!

> [!NOTE]
> **Note:** There is going to be a lot of file updating and editing in this lesson. Please make sure to save :floppy_disk: all your work after you have created new content or made any changes before you proceed to the next step.

## What You Will Build In This Lesson

1. **Part 1:** A **Log in** page and a **Log out** button.
2. **Part 2:** A **Register** page where new users create their own account.
3. **Part 3:** Private data. Each topic gets an **owner**, and every page checks that the person asking is that owner.

> [!IMPORTANT]
> **Before you start:** you need the superuser account you made in Lesson 1, Step 11, and you need to remember its username and password. Part 3 depends on that account. If you forgot the password, run `python manage.py changepassword yourusername` (use your superuser's name) to set a new one.

## Part 1: Logging In and Out

### Step 1: The Accounts App

Our `journal` app contains all the urls, views, and templates that handle our prayer journal site. We now need a new app to control our user accounts. Separating user account management into its own app keeps the code organized and modular, as the journal app focuses on prayer content while accounts handle authentication.

Open the terminal window. Make sure your virtual environment is running and not the server (press `CTRL + C` to stop the server if it is running). Also make sure you are located in the `project_2` folder. Enter the following commands.

<pre class="console">
(.venv) $ python manage.py startapp accounts
(.venv) $ ls
accounts    journal     prayer_journal  static
db.sqlite3  manage.py   spec.md
(.venv) $ ls accounts
__init__.py     apps.py     models.py       views.py
admin.py        migrations  tests.py
</pre>

First we create the new app `accounts` then we look into the current working directory with the `ls` command. We see the files and folders that belong to `project_2` and among them is our new `accounts` app/folder. (On Windows PowerShell, `ls` lists the same items in a longer table format. That is fine.)

Next we look inside this `accounts` folder with the `ls accounts` command and we see some very familiar files. If you recall the lesson when we created the `journal` app, you will notice that the files here are very similar.

This is because our new app will also have its own urls, views, and templates for us to create, edit, and use.

### Step 2: Install the new app

Next, open the `settings.py` file found in the `prayer_journal` project folder and add the following app name into the `INSTALLED_APPS` list.

```python
# project_2/prayer_journal/settings.py
# --- snip ---
INSTALLED_APPS = [
    # My Apps
    'journal',
    'accounts',  # NEW !

    # Default Apps
    'django.contrib.admin',
    'django.contrib.auth',
# --- snip ---
```

And that is all it will take to include our `accounts` app into the project.

### Step 3: Account URLs must now be added

Next, we need to add in a path so that Django can find all the urls we are going to create in our accounts app. Let's modify the `prayer_journal/urls.py` file.

```python
# project_2/prayer_journal/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),  # NEW !
    path('', include('journal.urls')),
]
```

When a request arrives, Django first looks at the project's `urls.py` file, located in the project folder. This file serves as the central hub for URL routing. Django checks the patterns **from top to bottom** and uses the first one that matches. If a pattern points to an app via Django's `include()` function, Django chops off the part that matched (here `accounts/`) and hands the rest of the address to that app's own `urls.py` file. There, it matches the request against the app's defined URL patterns, which link to specific views.

### Step 4: The Default Login View

Now we will use the default log in page that comes with Django. In the `accounts` app folder, create a new `urls.py` file and update this file with the content below.

```python
# project_2/accounts/urls.py
# All this content is NEW !
"""Defines URL patterns for the accounts app."""
from django.urls import path, include

app_name = 'accounts'
urlpatterns = [
    # Include default auth urls.
    path('', include('django.contrib.auth.urls')),
]
```

`django.contrib.auth.urls` is a ready-made set of URLs that Django gives us for free, including `login/`, `logout/`, and several password-reset pages. Because they are included inside `accounts/`, the log in page will be at `http://localhost:8000/accounts/login/` and the log out address will be `http://localhost:8000/accounts/logout/`. Because of `app_name = 'accounts'`, we refer to them in templates as `'accounts:login'` and `'accounts:logout'`.

### Step 5: The Login Template

Right now, things are set to use Django's default log in view. We still need to make a template for this and by default Django's log in view looks for a template named `registration/login.html`. Make sure you create the `project_2/accounts/templates/registration` folder next (that is a `templates` folder inside `accounts`, and a `registration` folder inside `templates`). Then, inside the `registration` folder, create an html file named `login.html`

```html
<!-- project_2/accounts/templates/registration/login.html -->
<!-- All this content is NEW ! -->
{% extends 'journal/base.html' %}

{% block content %}

    {% if form.errors %}
        <p>Your username and password didn't match. Please try again.</p>
    {% endif %}

    <form action="{% url 'accounts:login' %}" method="post">
        {% csrf_token %}
        {{ form.as_div }}
        <button name="submit">Log in</button>
        <input type="hidden" name="next" value="{{ next }}" />
    </form>

{% endblock content %}
```

`{{ form.as_div }}` renders the username and password fields as `<div>` elements for easy styling.

The hidden `next` field remembers where the user was trying to go. For example, if a logged-out user clicks **Prayer Topics**, Django sends them to the log in page first, and after they log in, `next` takes them straight to the topics page. If there is no `next`, Django uses the `LOGIN_REDIRECT_URL` setting we add next.

### Step 6: Login and logout redirection

Django needs to know where to redirect the user when he or she logs in or out of our web application. Open the `project_2/prayer_journal/settings.py` file and scroll to the bottom of the file. Enter in the following redirection values.

```python
# project_2/prayer_journal/settings.py
# --- snip --- (at the very bottom of the file)

# My settings  # NEW !
LOGIN_REDIRECT_URL = 'journal:index'  # NEW !
LOGOUT_REDIRECT_URL = 'journal:index'  # NEW !
```

This means that when the user logs in or out the user will be redirected to the `index.html` page for our journal app. If they are logging in, then they will see their own data (eventually), if logging out, it will be the base home page without any of our topics or entries available to them. Eventually a user who is not logged in will also not be able to access any of the other pages in our app.

### Step 7: Adding in the log in link

Now it is time to go to our beloved `base.html` file and add in the log in link. Open the `base.html` file, found in the `journal/templates/journal` folder.

```html
<!-- project_2/journal/templates/journal/base.html -->
{% load static %}
<p>
    <a href="{% url 'journal:index' %}">
        <img src="{% static 'resources/images/journal.png' %}" alt="My Prayer Journal"/>
    </a>
    - <a href="{% url 'journal:topics' %}">Prayer Topics</a> -
    <!-- NEW !: Begins here -->
    {% if user.is_authenticated %}
        Hello, {{ user.username }}.
    {% else %}
        <a href="{% url 'accounts:login' %}">Log in</a>
    {% endif %}
    <!-- NEW !: Ends here -->
</p>
{% block content %}{% endblock content %}
```

Django makes a `user` variable available in **every** template. `user.is_authenticated` is `True` when someone is logged in.

### Step 8: Using the default Django log in page

Once all your data is saved, run the server if you need to and then go to the following url in your browser: `localhost:8000/admin`. If you are still logged in to the admin site from Lesson 1, find the **Log out** button in the upper right hand corner of the page and log out. When you are successfully logged out, go to the url: `http://localhost:8000/accounts/login/`. This is the default log in page. Enter your superuser's username and password and you should be re-directed to the home page of our app, which now says "Hello, " and your username.

> [!TIP]
> **Checkpoint:** Log in with a wrong password on purpose. You should see "Your username and password didn't match." Then log in correctly and see your name at the top of the page.

Next, it is time to provide our user with a way of logging out of our web application.

### Step 9: Time to log out

Since Django 5.0, the log out view **only** accepts POST requests. A plain `<a href="...logout/">` link (a GET request) no longer works and shows a "405 Method Not Allowed" error. Why? If logging out happened with a simple link, any other website could quietly load that link and force our users to log out when they wish not to. So, just like our delete buttons in Lesson 3, logging out needs a small form with a `{% csrf_token %}`.

Open the `journal/templates/journal/base.html` file and update the html script as follows.

```html
<!-- project_2/journal/templates/journal/base.html -->
{% load static %}
<p>
    <a href="{% url 'journal:index' %}">
        <img src="{% static 'resources/images/journal.png' %}" alt="My Prayer Journal"/>
    </a>
    - <a href="{% url 'journal:topics' %}">Prayer Topics</a> -
    {% if user.is_authenticated %}
        Hello, {{ user.username }}.
    {% else %}
        <a href="{% url 'accounts:login' %}">Log in</a>
    {% endif %}
</p>

<!-- NEW !: Begins here -->
{% if user.is_authenticated %}
    <hr />
    <form action="{% url 'accounts:logout' %}" method="post">
        {% csrf_token %}
        <button name="submit">Log out</button>
    </form>
{% endif %}
<!-- NEW !: Ends here -->

{% block content %}{% endblock content %}
```

So, why is the form **below** the `</p>` instead of inside it? In HTML, a `<form>` is not allowed inside a `<p>` paragraph, so the browser would quietly break the paragraph apart. Keeping the form outside avoids that. The `<hr />` tag stands for _horizontal rule_. It draws a horizontal dividing line across the page, separating the navigation from the log out button. Luckily, _we have already added in the `LOGOUT_REDIRECT_URL` setting in our `settings.py` file._ Run the server and now you should have a log out button in the web application.

> [!NOTE]
> **Research Opportunity:** Ask an AI assistant or search online: "Do you agree or disagree with the following sentence? 'Logout requests should always be submitted as POST requests.'" Then read the official answer in the [Django 5.0 release notes](https://docs.djangoproject.com/en/5.2/releases/5.0/#features-removed-in-5-0) (search the page for "LogoutView").

> [!TIP]
> **Checkpoint:** Click **Log out**. You should return to the home page and see the **Log in** link again.

## Part 2: Registering New Users

Next, it's time to build a little interface where new users can create their own account and log into our web application. There is something important to note here. Once we accomplish this we are going to see an undesired result. What is that result? None of the data for topics or entries will be separated. This means that any user can see any other user's topics and entries. We will fix this in Part 3 so that all topics and entries will be private, but just be aware of this _feature_ for now.

### Step 10: A user registration URL

Open the `accounts/urls.py` file and add in the following update to the code.

```python
# project_2/accounts/urls.py
"""Defines URL patterns for the accounts app."""
from django.urls import path, include

from . import views  # NEW !

app_name = 'accounts'
urlpatterns = [
    # Include default auth urls.
    path('', include('django.contrib.auth.urls')),
    # Registration page.  # NEW !
    path('register/', views.register, name='register'),  # NEW !
]
```

The line `path('register/', views.register, name='register')` matches with the browser url: `http://localhost:8000/accounts/register/` and sends the request to the `register()` view which we will create now.

### Step 11: The Register View Function

Open `accounts/views.py`, delete what is there, and type in the following.

```python
# project_2/accounts/views.py
# All this code below is NEW !
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm


def register(request):
    """Register a new user."""
    if request.method != 'POST':
        # Display blank registration form.
        form = UserCreationForm()
    else:
        # Process completed form.
        form = UserCreationForm(data=request.POST)

        if form.is_valid():
            new_user = form.save()
            # Log the user in and redirect to home page.
            login(request, new_user)
            return redirect('journal:index')

    # Display a blank or invalid form.
    context = {'form': form}
    return render(request, 'registration/register.html', context)
```

What does the `register()` function do? It should display a blank form for a new user to enter username and password information at first request, process that information when submitted, and then log the new user into our web application.

The process of logging a new user in and recording username and password data is complex and if not done correctly, dangerous to the new user's data. This is why we are going to let Django's default `login` function, and `UserCreationForm` class do the heavy lifting for us. `UserCreationForm` asks for a username, a password, and the password again, checks that the password is strong enough, and stores the password safely (scrambled, or _hashed_, never as plain text).

Now its time for the register template.

### Step 12: The Register Template

Create a new `register.html` file in the `accounts/templates/registration` folder. Open the file and add in the new content.

```html
<!-- project_2/accounts/templates/registration/register.html -->
<!-- All this content is NEW ! -->
{% extends 'journal/base.html' %}

{% block content %}

<p>Create your account</p>

<form action="{% url 'accounts:register' %}" method="post">
    {% csrf_token %}
    {{ form.as_div }}
    <button name="submit">Register</button>
</form>

{% endblock content %}
```

We do not need our own error message here. If something is wrong (the username is taken, the passwords do not match, or the password is too short or too common), `{{ form.as_div }}` shows Django's exact error message right next to the field that has the problem.

Now we add in a conditional link to display a registration option if the user is not logged into our web app.

### Step 13: Linking to the Registration Page

Now let's add in the link to our registration page directly into our `base.html` file. This link will be _conditional_. This means that if the user is already logged in, there is no point in displaying the link. Only when the user first comes to our web app as a logged out user will this link display to the browser window. Here is the **complete** `base.html` file at this point.

```html
<!-- project_2/journal/templates/journal/base.html -->
{% load static %}
<p>
    <a href="{% url 'journal:index' %}">
        <img src="{% static 'resources/images/journal.png' %}" alt="My Prayer Journal"/>
    </a>
    - <a href="{% url 'journal:topics' %}">Prayer Topics</a> -
    {% if user.is_authenticated %}
        Hello, {{ user.username }}.
    {% else %}
        <a href="{% url 'accounts:register' %}">Register</a> -  <!-- NEW LINK! -->
        <a href="{% url 'accounts:login' %}">Log in</a>
    {% endif %}
</p>

{% if user.is_authenticated %}
    <hr />
    <form action="{% url 'accounts:logout' %}" method="post">
        {% csrf_token %}
        <button name="submit">Log out</button>
    </form>
{% endif %}

{% block content %}{% endblock content %}
```

> [!TIP]
> **Checkpoint:** Log out, click **Register**, and create a second test account (for example `testuser2`). After you click **Register** you should be logged in automatically and see "Hello, testuser2." Write this username and password down. You will use it to test privacy in Part 3.

> [!NOTE]
> **About the textbook's "A Possible Problem" section:** Django **5.1.0** briefly added a "Password-based authentication: Enabled / Disabled" choice to `UserCreationForm`. That was a bug, and it was fixed in Django 5.1.1. In Django 5.2 the plain `UserCreationForm` shown above does **not** show that choice, and the textbook's `CustomUserCreationForm` now crashes with `KeyError: 'usable_password'`. So skip that section of the textbook.

## Part 3: Making Data Private

Each user should have access only to their own topics and prayer entries, ensuring privacy and security. To achieve this, we must update the `Topic` model to include an **owner**. Additionally, we need to restrict page access to prevent unauthorized users from bypassing security and entering the web app. We can accomplish this by implementing the `@login_required` decorator, which restricts access based on the user's authentication status.

### Step 14: Restricting Access with login_required

Only registered and authenticated users should have access to their topics. Open the `journal/views.py` file and add in the following changes.

```python
# project_2/journal/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required  # NEW !
from django.views.decorators.http import require_POST

from .models import Topic, Entry
from .forms import TopicForm, EntryForm

# --- snip ---

@login_required  # NEW !
def topics(request):
    """Show all topics."""
    # --- snip ---
```

Django now understands that the topics view (and hence the topics page) is restricted to only authenticated users who are logged in. Now return to the `project_2/prayer_journal/settings.py` file and add in the new variable for `LOGIN_URL`.

```python
# project_2/prayer_journal/settings.py
# My settings
LOGIN_REDIRECT_URL = 'journal:index'
LOGOUT_REDIRECT_URL = 'journal:index'
LOGIN_URL = 'accounts:login'  # NEW !
```

This will tell Django where to redirect a user who is not logged in, but clicks on a link that is protected by the `@login_required` decorator.

If you want to see what the results are from all this labor, log out of the web app and then click on `Prayer Topics`. You should be redirected to the log in page, and the address bar will show `?next=/topics/` at the end.

**Now add the `@login_required` decorator to our remaining views.** Put it on the line directly above each `def`. Do this now for:

* topic
* new_topic
* new_entry
* edit_entry
* delete_entry
* delete_topic

For the two delete views, the order matters. Put `@login_required` on top and `@require_POST` underneath it:

```python
# project_2/journal/views.py
# --- snip ---
@login_required  # NEW !
@require_POST
def delete_entry(request, entry_id):
    # --- snip ---
```

Do **not** add it to `index`. Everyone, even logged-out visitors, should be able to see the home page.

If you try to access these views now without being logged in you will automatically be redirected to the log in page.

Ok, that part is done, but our topics are still _all for one and one for all_. Lets fix that.

### Step 15: Topic Data Privatization

We are about to modify one of our models that already has information in our database. This means that once we modify our `Topic` model, Django is going to ask us a question. Just be prepared for this, it is coming soon.

Open the `journal/models.py` file and make the following changes/additions.

```python
# --- project_2/journal/models.py ---
from django.db import models
from django.contrib.auth.models import User  # NEW !


class Topic(models.Model):
    """A topic the user wants to pray about."""
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)  # NEW !

    def __str__(self):
        """Return a string representation of the model."""
        return self.text

# --- snip ---
```

We import the `User` class from `django.contrib.auth`. This will take care of more of the heavy lifting that we do not want to code for by ourselves. Using Django's built-in User model saves us from writing complex authentication code ourselves. This will create a foreign key relationship to the `User` model. If a user is deleted then say _bye bye_ to all of its topics and entries as well.

### Step 16: Migrating the database

Ok, get ready now for that question I spoke about earlier. We have altered our model, so Django wants you to help it find the best way to _re-configure_ things so that the data in the database is not corrupted. Your existing topics were created before there was an `owner` field, so Django needs to know who should own them. A better idea would be to have all this planned out ahead of time so you do not have to alter models later on, but these lessons are for educational purposes, and so this was the better path. This should not hurt too much.

First, find out the id number of your superuser. In most projects it is `1`, but let's be sure.

<pre class="console">
(.venv) $ python manage.py shell
>>> from django.contrib.auth.models import User
>>> for user in User.objects.all():
...     print(user.id, user.username)
...
1 yourusername
2 testuser2
>>> exit()
</pre>

The first number on your superuser's line is its id. (You may see a line such as "8 objects imported automatically (use -v 2 for details)." when the shell starts. That is normal in Django 5.2.)

Halt the server if you need to and in the terminal window type in the following commands and get the following output. When prompted, select option `1` to provide a default value, then enter your superuser's id (usually `1`).

<pre class="console">
(.venv) $ python manage.py makemigrations journal
It is impossible to add a non-nullable field 'owner' to topic without specifying a default. This is because the database needs something to populate existing rows.
Please select a fix:
 1) Provide a one-off default now (will be set on all existing rows with a null value for this column)
 2) Quit and manually define a default value in models.py.
Select an option: <mark>1</mark>
Please enter the default value as valid Python.
The datetime and django.utils.timezone modules are available, so it is possible to provide e.g. timezone.now as a value.
Type 'exit' to exit this prompt
>>> <mark>1</mark>
Migrations for 'journal':
  journal/migrations/0002_topic_owner.py
    + Add field owner to topic
(.venv) $ python manage.py migrate
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, journal, sessions
Running migrations:
  Applying journal.0002_topic_owner... OK
(.venv) $
</pre>

All of your old topics now belong to your superuser.

Now all we have done here is set up the stage for separating our topic and user data. We have not completely followed through with it yet.

### Step 17: Showing Only Your Own Topics

Open the `journal/views.py` file and add in the following update into the `topics` view function.

```python
# project_2/journal/views.py
@login_required
def topics(request):
    """Show all topics."""
    topics = Topic.objects.filter(owner=request.user).order_by('date_added')  # NEW UPDATE !
    context = {'topics': topics}
    return render(request, 'journal/topics.html', context)
```

Now, when a user who is logged in requests the topics page, our topics are run through a filter that keeps **only** the topics whose `owner` is the user currently logged in to our web application. `request.user` is the logged-in user, and Django puts it into every request for us.

### Step 18: Connecting New Topics with the Current User

If you try to add a new topic right now, you will get an `IntegrityError` because a new topic has no owner. We fix this with the same `commit=False` pattern we used for entries in Lesson 2.

```python
# project_2/journal/views.py
# --- snip ---
@login_required
def new_topic(request):
    """Allow user to add a new prayer topic."""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = TopicForm()
    else:
        # POST data submitted; process the data.
        form = TopicForm(data=request.POST)
        if form.is_valid():
            new_topic = form.save(commit=False)  # NEW !
            new_topic.owner = request.user  # NEW !
            new_topic.save()  # NEW !
            return redirect('journal:topics')

    # Display a blank or invalid form.
    context = {'form': form}
    return render(request, 'journal/new_topic.html', context)
```

### Step 19: Closing the Backdoors

We are not quite secure yet. Our web app is still _hackable_. Log in as `testuser2`, then type `localhost:8000/topics/1/` into the address bar. You can read your superuser's private topic! The topics **list** is filtered, but the other pages will still show (or change, or delete) anything if you type the right number into the address bar. That is a backdoor.

The fix is the same two lines in every view that works with a single topic or entry: look up the topic, and if it does not belong to the person asking, pretend it does not exist by raising `Http404`. First add the import at the top of `views.py`.

```python
# project_2/journal/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import Http404  # NEW import!
from django.views.decorators.http import require_POST
# --- snip ---
```

Now add the ownership check (the lines marked `# NEW !`) to **each** of these five views.

```python
# project_2/journal/views.py
# --- snip ---
@login_required
def topic(request, topic_id):
    """Show a single topic and all its entries."""
    topic = get_object_or_404(Topic, id=topic_id)
    # Make sure the topic belongs to the current user.  # NEW !
    if topic.owner != request.user:  # NEW !
        raise Http404  # NEW !

    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'journal/topic.html', context)

# --- snip ---

@login_required
def new_entry(request, topic_id):
    """Add a new prayer entry for a specific topic."""
    topic = get_object_or_404(Topic, id=topic_id)
    if topic.owner != request.user:  # NEW !
        raise Http404  # NEW !

    if request.method != 'POST':
        # --- snip ---


@login_required
def edit_entry(request, entry_id):
    """Edit an existing entry."""
    entry = get_object_or_404(Entry, id=entry_id)
    topic = entry.topic
    if topic.owner != request.user:  # NEW !
        raise Http404  # NEW !

    if request.method != 'POST':
        # --- snip ---


@login_required
@require_POST
def delete_entry(request, entry_id):
    """Delete an entry."""
    entry = get_object_or_404(Entry, id=entry_id)
    topic = entry.topic
    if topic.owner != request.user:  # NEW !
        raise Http404  # NEW !
    entry.delete()
    return redirect('journal:topic', topic_id=topic.id)


@login_required
@require_POST
def delete_topic(request, topic_id):
    """Delete a topic and all of its entries."""
    topic = get_object_or_404(Topic, id=topic_id)
    if topic.owner != request.user:  # NEW !
        raise Http404  # NEW !
    topic.delete()
    return redirect('journal:topics')
```

Why a 404 ("Page not found") instead of an "access denied" message? A 404 does not even admit that the topic exists, so a snoop learns nothing.

We now have a fully functional prayer journal that can handle user account creation, log in and log out. The data is now separated. But.. Our app doesn't look very stylish does it? That is what the next lesson is about. It's all about STYLE!!

## Lesson Checkpoint

Test with **two** accounts. Before you move on to Lesson 5, make sure **all** of these work:

- [ ] Logged out, clicking **Prayer Topics** sends you to the log in page.
- [ ] **Register** creates a new account and logs you in.
- [ ] **Log out** works and returns you to the home page.
- [ ] Logged in as `testuser2`, the topics page shows **only** `testuser2`'s topics.
- [ ] Logged in as `testuser2`, typing the address of your superuser's topic (for example `localhost:8000/topics/1/`) shows "Page not found (404)."
- [ ] New topics you add appear only for the account that added them.

> [!NOTE]
> While `DEBUG = True`, Django's 404 page is a yellow "Page not found" debug page. On the live site in Lesson 6 it will be a plain "Not Found" page.

## Common Mistakes

> [!WARNING]
> **Common Mistakes (and how to fix them)**
>
> * **`NameError: name 'accounts' is not defined`.** You wrote `app_name = accounts` without quotes. It must be `app_name = 'accounts'`.
> * **`TemplateDoesNotExist: registration/login.html`.** The template must be at `accounts/templates/registration/login.html`, and `'accounts'` must be in `INSTALLED_APPS`. Restart the server after creating the folders.
> * **Clicking "Log out" shows "405 Method Not Allowed".** You used a link (`<a href=...>`) for log out. Since Django 5.0 log out must be a POST `<form>` with `{% csrf_token %}`.
> * **`NoReverseMatch` ... `'accounts' is not a registered namespace`.** `path('accounts/', include('accounts.urls'))` is missing from `prayer_journal/urls.py`, or `app_name` is missing from `accounts/urls.py`.
> * **`IntegrityError` ... `FOREIGN KEY constraint failed` (or `owner_id contains a value '1' that does not have a corresponding value in auth_user.id`) during `migrate`.** The default owner id you typed does not belong to any user. Create the superuser first, check its id (Step 16), then delete the new `0002_topic_owner.py` file and run `makemigrations` again with the right id.
> * **`IntegrityError: NOT NULL constraint failed: journal_topic.owner_id` when adding a topic.** `new_topic` still calls `form.save()`. Use the `commit=False` version in Step 18.
> * **`AttributeError: 'AnonymousUser' object has no attribute ...`, or a logged-out visitor sees a crash.** A view is missing `@login_required`.
> * **Another user can still see your topic by typing its number.** One of the five views in Step 19 is missing the `if topic.owner != request.user: raise Http404` check.
> * **`KeyError: 'usable_password'`.** You followed the textbook's `CustomUserCreationForm` section. Remove it and use the plain `UserCreationForm` (Step 11).

## Beyond Python

Just as we trust God's clear guidance to guard our hearts (Proverbs 4:23), other technologies can simplify complex tasks like user authentication. Firebase, a platform from Google, offers an easy way to add login and registration features to web apps using JavaScript, without building a full backend. With Firebase Authentication, you can let users sign in using email, Google, or even anonymous accounts, keeping their data secure in the cloud. Try exploring Firebase to see how JavaScript can complement Django's server-side power.

**Learn More**: [Firebase Authentication Docs](https://firebase.google.com/docs/auth)

## Challenge

> [!TIP]
> Make a copy of your `project_2` folder before you try a challenge. Lesson 5 assumes your project matches this lesson exactly.

**Challenge 1: Don't Repeat Yourself**

The same three lines (`if topic.owner != request.user: raise Http404`) now appear in five views. Programmers call repeated code a "smell." Write a helper function `check_topic_owner(topic, user)` at the top of `journal/views.py` that raises `Http404` when the owner does not match, and call it in all five views. Then test with two accounts to prove nothing broke.

**Online Search Text**: "Django view ownership check helper" or "DRY principle Python"

**Challenge 2: Add Bible Verses to Entries**

Extend the journal app by allowing users to associate Bible verses with their prayer entries, creating a deeper connection to scripture. Build a `BibleVerse` model with fields for `reference` (e.g., "John 3:16") and `verse_text` (the verse content). Link it to the `Entry` model so each entry can have one or more verses. Update the entry creation process to include verse input, and display verses on the entry's detail page.

**Steps to Guide You**:
1. In `journal/models.py`, create a `BibleVerse` model with `reference` (CharField), `verse_text` (TextField), and a `ForeignKey` to `Entry` with `on_delete=models.CASCADE`.
2. Run migrations (`python manage.py makemigrations` and `python manage.py migrate`) to update the database. Back up your project first to avoid data loss.
3. Create a `BibleVerseForm` in `journal/forms.py`, or add extra fields to the new entry page, so the user can type a verse.
4. Modify the `new_entry()` view to save verses alongside the entry, and update `topic.html` to display verses below each entry with `{% for verse in entry.bibleverse_set.all %}`.
5. Test by creating an entry with a verse and verifying it appears correctly.

**Online Search Text**: "Django ForeignKey model relationship" or "Django form multiple fields"

> [!WARNING]
> **Note:** This challenge involves database changes, so save a copy of your project before proceeding. Mistakes during migrations can affect your data, but trial and error is a powerful way to learn!

**Challenge 3: Add a User Profile Page**

Create a simple user profile page where users can view their account details, such as their username and the number of topics they've created. This page should be accessible only to logged-in users and display personalized information to enhance their experience.

**Steps to Guide You**:
1. In `accounts/urls.py`, add a URL pattern like `path('profile/', views.profile, name='profile')`.
2. Create a `profile()` view in `accounts/views.py`, protected with `@login_required`, that counts the user's topics using `Topic.objects.filter(owner=request.user).count()`. (You will need `from journal.models import Topic`.)
3. Build a `profile.html` template in `accounts/templates/registration/` to display the username and topic count.
4. Add a profile link to `base.html`, visible only when `user.is_authenticated`.
5. Test by logging in and visiting `/accounts/profile/` to confirm your details display correctly.

**Online Search Text**: "Django user profile view" or "Django template user data"

## Summary

In this lesson, we built a secure user authentication system for our prayer journal app, ensuring each user's data remains private and personal. We created an `accounts` app to handle registration, login, and logout, updated URLs and templates to support these features, and used Django's `UserCreationForm` and `@login_required` decorator to streamline and protect access. We learned that, like deleting, logging out must be a POST request. By modifying the `Topic` model with an `owner` field and performing migrations, we privatized data so users only see their own topics and entries. We also added `Http404` checks to every view that touches a single topic or entry to close the backdoors, mirroring the care we take to guard our hearts in faith (Proverbs 4:23). These steps make our app both functional and secure, ready for styling in the next lesson.

**Projected Lesson Read Time: Relative to the student.**

&#169; 2025 LogosTeach - All Rights Reserved.
