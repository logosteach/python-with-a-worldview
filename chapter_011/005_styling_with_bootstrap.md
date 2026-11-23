---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-11-22
chapter_number: 11
lesson_number: 5
lesson_title: Styling with Bootstrap
---

# Styling with Bootstrap

> [!NOTE]
> **Note:** Make sure to try each of these code snippets below on your own. Don't just read. Do! You will learn more from typing the code and making mistakes along the way than you will from just reading.

> [!IMPORTANT]
> **Updated Lesson (November 2026).** Tested with **Python 3.13**, **Django 5.2 LTS**, and **Bootstrap 5.3.9**. This lesson starts exactly where [Lesson 4](004_creating_user_accounts.md) ended. **Changes from the textbook:** `STATIC_ROOT` is now a required step (not optional), the delete buttons stay as POST forms, and the log out button now sits correctly inside the navbar. If the textbook and this page disagree, follow this page.

## Lesson Outline

- [Styling with Bootstrap](#styling-with-bootstrap)
  - [Lesson Outline](#lesson-outline)
  - [Introduction](#introduction)
  - [What You Will Build In This Lesson](#what-you-will-build-in-this-lesson)
  - [What is Bootstrap?](#what-is-bootstrap)
  - [Step 1: Downloading Bootstrap CSS and JS](#step-1-downloading-bootstrap-css-and-js)
  - [Step 2: Plugging in Bootstrap](#step-2-plugging-in-bootstrap)
  - [Step 3: Create a custom stylesheet of your own](#step-3-create-a-custom-stylesheet-of-your-own)
  - [Step 4: Static Files Settings](#step-4-static-files-settings)
  - [Step 5: A brand new base template](#step-5-a-brand-new-base-template)
    - [Bootstrap classes](#bootstrap-classes)
    - [Bootstrap Docs](#bootstrap-docs)
  - [Step 6: A brand new index template](#step-6-a-brand-new-index-template)
  - [Step 7: Seeing our progress](#step-7-seeing-our-progress)
  - [Step 8: A Customized Stylesheet](#step-8-a-customized-stylesheet)
  - [Step 9: Styling the Remaining Templates](#step-9-styling-the-remaining-templates)
    - [Styling our Topics Template](#styling-our-topics-template)
    - [Styling the Topic Template](#styling-the-topic-template)
    - [Styling the New Topic Template](#styling-the-new-topic-template)
    - [Styling the New Entry Template](#styling-the-new-entry-template)
    - [Styling the Edit Entry Template](#styling-the-edit-entry-template)
  - [Step 10: Preparing our static files](#step-10-preparing-our-static-files)
  - [Lesson Checkpoint](#lesson-checkpoint)
  - [Common Mistakes](#common-mistakes)
  - [Beyond Python](#beyond-python)
  - [Challenge](#challenge)
  - [Summary](#summary)

## Introduction

Colossians 3:12 (NKJV) - "Therefore, as the elect of God, holy and beloved, put on tender mercies, kindness, humility, meekness, longsuffering;"

Just as God adorns our hearts with his virtues, working His graces into us, to reflect God's love, we can enhance our prayer journal app with Bootstrap to make it visually appealing and user-friendly. In this lesson, we'll integrate Bootstrap's CSS and JavaScript to style our Django app, creating a responsive, professional interface with navigation bars, carousels, and custom designs. We'll revamp templates like `base.html` and `index.html`, apply Bootstrap classes for layout and spacing, and prepare static files for deployment, ensuring our journal feels inviting and personal.

> [!NOTE]
> **Note:** There is going to be a lot of file updating and editing in this lesson. Please make sure to save :floppy_disk: all your work after you have created new content or made any changes before you proceed to the next step.

## What You Will Build In This Lesson

1. A navigation bar across the top of every page that folds into a "hamburger" menu on phones.
2. A home page with a sliding picture carousel.
3. Styled lists, buttons, and forms on every page.
4. A `staticfiles` setting that is ready for the live server in Lesson 6.

## What is Bootstrap?

Bootstrap is a very popular, open source CSS and JavaScript framework that makes styling any site much simpler. Bootstrap's responsive design ensures your app looks great on phones, tablets, and desktops. It is a more efficient way to develop faster and _snazzy_ looking responsive web-pages. In essence it is a styling toolbox made by a group of professionals who realized that their styling formats and scripts could be placed into a repository and shared with the rest of the world. Voila! Bootstrap was born!

With bootstrap, you can grab pre-made styles and components like buttons, forms, navigation bars, layouts and a whole lot more and plug them directly into your Django app. Let's get started downloading and plugging bootstrap into our web application.

## Step 1: Downloading Bootstrap CSS and JS

First, open a web-browser and go to the following link. [https://getbootstrap.com/docs/5.3/getting-started/download/](https://getbootstrap.com/docs/5.3/getting-started/download/)

Under **Compiled CSS and JS**, **click on the Download button**.

A zip file will be downloaded to the default download folder you have set on your machine. The file will be named something like `bootstrap-5.3.9-dist.zip` (current as of November 2026; any `5.3.x` version works with this lesson). Unzip this file and copy :clipboard: the internal `css` and `js` folders.

> [!TIP]
> **Windows:** right-click the zip file and choose **Extract All...** first. If you only double-click it, you are looking _inside_ the zip, and copying from there sometimes fails. **macOS:** double-click the zip file and Finder creates an unzipped folder next to it.

## Step 2: Plugging in Bootstrap

Next, navigate to `project_2/static/` in your project root. Paste in the `css` and `js` folders you copied into this static folder. Your static folder should now look something like this.

![new static folder](images/static_folder_css_js.png)

> [!TIP]
> **Try it!:** Expand the css and js folders to see all the files you added into your project. The two we will actually use are `css/bootstrap.min.css` and `js/bootstrap.bundle.min.js`. Make sure the folders are `static/css` and `static/js`, **not** `static/bootstrap-5.3.9-dist/css`.

## Step 3: Create a custom stylesheet of your own

Open the `project_2/static/css` folder and if you do not already have a file named `custom.css` in that folder, create an empty file with this name. We will also be adding in a few of our own custom styles into our project later on.

## Step 4: Static Files Settings

Right now we have everything configured for development. When `DEBUG = True`, Django's development server finds and serves our static files for us. A live server does not do this. In Lesson 6, PythonAnywhere will serve all our static files from **one** folder, and Django needs to know where that folder is. That folder is called `STATIC_ROOT`. **This step is required. Without it, the `collectstatic` command in Step 10 and Lesson 6 will fail.**

Open the `settings.py` file located in the `prayer_journal` folder, and then navigate to the section of the code where we set `STATIC_URL`. Make it look like this.

```python
# project_2/prayer_journal/settings.py
STATIC_URL = 'static/'  # Make sure this is here
STATICFILES_DIRS = [BASE_DIR / 'static']  # Make sure this is here (Lesson 1)
STATIC_ROOT = BASE_DIR / 'staticfiles'  # NEW !
```

Three settings, three different jobs:

| Setting | What it means |
| --- | --- |
| `STATIC_URL` | The start of the web **address** for static files, like `/static/css/custom.css`. |
| `STATICFILES_DIRS` | Extra folders where **you** keep static files while you develop (our `static` folder). |
| `STATIC_ROOT` | The **one** folder that `collectstatic` copies everything into for the live server. Django creates it for you. |

> [!WARNING]
> `STATIC_ROOT` and `STATICFILES_DIRS` must point to **different** folders. If both point to `static`, Django stops with the error `The STATICFILES_DIRS setting should not contain the STATIC_ROOT setting.`

Next, make sure `'django.contrib.staticfiles'` is still in your `INSTALLED_APPS` list (it is there by default), and that `DEBUG = True` while you develop on your own computer.

```python
INSTALLED_APPS = [
    # My Apps
    'journal',
    'accounts',

    # Default Apps
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',  # VERIFY THIS IS HERE!
]
```

## Step 5: A brand new base template

Next up, we are going to completely re-vamp our `base.html` file so that it includes a Django tag that loads static content and that the appropriate links are created for applying our bootstrap css and js files. Replace **everything** in `journal/templates/journal/base.html` with the following.

> [!NOTE]
> **Note:** This template includes extensive code, so type carefully!

```html
<!-- project_2/journal/templates/journal/base.html -->
<!-- A brand new base.html file -->
{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}My Prayer Journal{% endblock title %}</title>
    <link rel="icon" href="{% static 'resources/images/favicon.ico' %}">
    <!-- Bootstrap CSS -->
    <link href="{% static 'css/bootstrap.min.css' %}" rel="stylesheet">
    <!-- Our own custom CSS (loaded AFTER Bootstrap so it can override it) -->
    <link href="{% static 'css/custom.css' %}" rel="stylesheet">
</head>
<body>
    <nav class="navbar navbar-expand-lg bg-body-tertiary">
        <div class="container-fluid">
            <a class="navbar-brand" href="{% url 'journal:index' %}">
                <img src="{% static 'resources/images/favicon-32x32.png' %}"
                     alt="Logo" width="30" height="30" class="d-inline-block align-top">
                My Prayer Journal
            </a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse"
                    data-bs-target="#navbarNav" aria-controls="navbarNav"
                    aria-expanded="false" aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav me-auto mb-2 mb-lg-0">
                    <li class="nav-item">
                        <a class="nav-link" href="{% url 'journal:topics' %}">Topics</a>
                    </li>
                </ul>
                <ul class="navbar-nav mb-2 mb-lg-0">
                    {% if user.is_authenticated %}
                        <li class="nav-item">
                            <span class="nav-link">Hello, {{ user.username }}</span>
                        </li>
                        <li class="nav-item">
                            <form action="{% url 'accounts:logout' %}" method="post">
                                {% csrf_token %}
                                <button type="submit" class="btn btn-outline-secondary btn-sm mt-1">Log out</button>
                            </form>
                        </li>
                    {% else %}
                        <li class="nav-item">
                            <a class="nav-link" href="{% url 'accounts:login' %}">Log in</a>
                        </li>
                        <li class="nav-item">
                            <a class="nav-link" href="{% url 'accounts:register' %}">Create a new account</a>
                        </li>
                    {% endif %}
                </ul>
            </div>
        </div>
    </nav>

    <!-- Main content block -->
    <div class="container mt-4">
        {% block content %}{% endblock content %}
    </div>

    <!-- Bootstrap JS (includes Popper) -->
    <script src="{% static 'js/bootstrap.bundle.min.js' %}"></script>
</body>
</html>
```

**Check for Typos! This will be the first cause of all errors you encounter!**

At the very top of this document you will see the Django tag `{% load static %}`. This turns on the `{% static %}` tag for **this** template file. Every `{% static ... %}` tag in the file must come **after** `{% load static %}`, or Django stops with the error `Invalid block tag ... 'static'. Did you forget to register or load this tag?`

> [!NOTE]
> `{% load static %}` is **not** passed down to child templates. Any child template (like `index.html`) that uses `{% static %}` must have its own `{% load static %}` line right after its `{% extends %}` line.

The order of the two `<link>` lines matters for a different reason. CSS stands for _Cascading_ Style Sheets. When two rules style the same thing equally, the rule that is loaded **later** wins. That is why `custom.css` comes **after** `bootstrap.min.css`: our own styles can override Bootstrap's.

Here is a link where you can learn more about how CSS works. [What is CSS?](https://www.w3schools.com/Css/css_intro.asp)

A few other things to notice:

* Every item in a Bootstrap navbar list goes inside an `<li class="nav-item">`, including the log out form. (The textbook placed the form directly in the `<ul>`, which is not valid HTML.)
* The `navbar-toggler` button is the "hamburger" &#9776; menu you see on small screens. It needs the Bootstrap JavaScript file at the bottom of the page to open and close.
* The `<link rel="icon">` line shows the small favicon on the browser tab.

### Bootstrap classes

So bootstrap classes are where the styling magic happens. &#127881; Let's talk about some very basic styles and then expand upon the basics. Perhaps the best place to start is by talking about margins and padding and how you set these attributes using bootstrap.

A margin is an amount of space that is placed _around_ an html element. There are four margin values. Top, Bottom, Left, Right. [Click Here for more information on margins](https://www.w3schools.com/Css/css_margin.asp)

Padding is an amount of space that is placed _inside_ or internally an html element. There are four padding values. Top, Bottom, Left, Right. [Click Here for more information on padding](https://www.w3schools.com/css/css_padding.asp)

In Bootstrap, `mt-4` means "**m**argin **t**op, size 4," `mb-3` means "margin bottom, size 3," and `p-3` means "padding on all sides, size 3." Sizes go from 0 to 5. Here is a link that will provide you with information on using bootstrap margins and padding. [Bootstrap Margins and Padding](https://getbootstrap.com/docs/5.3/utilities/spacing/#margin-and-padding)

### Bootstrap Docs

The `Docs` page on the `getbootstrap.com` site is the absolute best place to begin looking at, tinkering with, and understanding the various components that bootstrap can style. Here is the link for the document introduction page. [Bootstrap Docs Introduction](https://getbootstrap.com/docs/5.3/getting-started/introduction/)

## Step 6: A brand new index template

Next up, we are going to completely re-do our `index.html` file in the `journal/templates/journal` folder. We are going to include a carousel and add in some images that will transition on the page when the user first enters our site. Again, this is going to be a lot of content to type. Take your time, be careful and keep a look out for typos.

```html
<!-- project_2/journal/templates/journal/index.html - Replace everything. -->
{% extends "journal/base.html" %}
{% load static %}

{% block content %}
<h1>My Prayer Journal</h1>
<p>
    {% if user.is_authenticated %}
        Hello <strong>{{ user.username }}</strong>! You are logged in to your prayer journal.
    {% else %}
        Hello! You are not logged in.
    {% endif %}
</p>

<div class="container my-5">
    <div id="prayerCarousel" class="carousel slide" data-bs-ride="carousel">
        <div class="carousel-inner">
            <div class="carousel-item active">
                <img src="{% static 'resources/images/slide_1.jpg' %}" class="d-block w-100" alt="First slide">
            </div>
            <div class="carousel-item">
                <img src="{% static 'resources/images/slide_2.jpg' %}" class="d-block w-100" alt="Second slide">
            </div>
            <div class="carousel-item">
                <img src="{% static 'resources/images/slide_3.jpg' %}" class="d-block w-100" alt="Third slide">
            </div>
        </div>
        <button class="carousel-control-prev" type="button" data-bs-target="#prayerCarousel" data-bs-slide="prev">
            <span class="carousel-control-prev-icon" aria-hidden="true"></span>
            <span class="visually-hidden">Previous</span>
        </button>
        <button class="carousel-control-next" type="button" data-bs-target="#prayerCarousel" data-bs-slide="next">
            <span class="carousel-control-next-icon" aria-hidden="true"></span>
            <span class="visually-hidden">Next</span>
        </button>
    </div>
</div>

<p>Welcome to your prayer journal. Here you can keep track of your prayers and the answers you receive.</p>
{% endblock content %}
```

The `id="prayerCarousel"` on the carousel and the `data-bs-target="#prayerCarousel"` on both buttons must match **exactly** (the `#` means "the element with this id"). If they do not match, the arrows will not work.

To get the carousel feature working correctly, you will need the three image files `slide_1.jpg`, `slide_2.jpg` and `slide_3.jpg` in your `static/resources/images` folder. If you downloaded all of the [Django Project Image Files](project_images/) in Lesson 1, they are already there. These images are free stock photos where the photographer has been credited in the image. ***Always make sure you have full copyrights and privileges to all images and resources used in your applications.***

## Step 7: Seeing our progress

Once you have saved all your work, run the server and load the page as _localhost:8000_. You should see something like the following image below.

![Our Page is Now Styled](images/styled_page.png)

_Pretty snazzy huh?!_ :sunglasses: _The slideshow images might be very large on your screen. If this is the case, don't worry. We will fix that next with a customized style sheet._

> [!TIP]
> **Checkpoint:** Make your browser window narrow (or press `F12` and turn on the phone view). The navbar links should fold into a &#9776; button, and clicking it should open the menu. If the menu does not open, the `bootstrap.bundle.min.js` line is wrong.

## Step 8: A Customized Stylesheet

Before we begin styling our other pages, lets create some content in the `custom.css` file we created under `static/css`. Open this file now.

```css
/* project_2/static/css/custom.css */
/* All of this content is NEW ! */
p {
    font-size: 18pt;
}

textarea {
    padding: 10px;
}

.current_topic {
    color: rgb(40, 88, 209);
    font-weight: bold;
}

.list-group-item:hover {
    background-color: rgb(250, 250, 250);
}

.date {
    font-style: italic;
}

.carousel-item img {
    height: 500px;      /* Set desired height */
    object-fit: cover;  /* Crop to fit, maintaining aspect ratio */
    width: 100%;        /* Ensure full width */
}

.carousel {
    max-width: 800px;   /* Optional: limit width */
    margin: 0 auto;     /* Center horizontally */
}
```

Save all your files :floppy_disk: and then refresh the page.

If you added in the content into the `custom.css` file then you will see results immediately!

> [!TIP]
> **Don't see your CSS changes?** Browsers keep (cache) old copies of CSS files. Do a _hard refresh_: `CTRL + SHIFT + R` on Windows, `COMMAND + SHIFT + R` on macOS.

## Step 9: Styling the Remaining Templates

Ok, time to redo the rest of our templates. You can redo each entire file, or look through your current file and the one presented here and make any changes you see fit. **Keep the delete buttons as small POST forms** (Lesson 3). Do not change them back into links.

### Styling our Topics Template

```html
<!-- project_2/journal/templates/journal/topics.html -->
{% extends 'journal/base.html' %}

{% block content %}
<h2 class="h2 mb-3 text-muted">Prayer Topics</h2>

<ul class="list-group mb-3">
    {% for topic in topics %}
        <li class="list-group-item d-flex justify-content-between align-items-center">
            <a href="{% url 'journal:topic' topic.id %}">{{ topic.text }}</a>
            <form action="{% url 'journal:delete_topic' topic.id %}" method="post"
                  onsubmit="return confirm('Delete this topic and ALL of its entries?');">
                {% csrf_token %}
                <button type="submit" class="btn btn-sm btn-outline-danger" aria-label="Delete topic">&#x2421;</button>
            </form>
        </li>
    {% empty %}
        <li class="list-group-item">No prayer topics have been added yet.</li>
    {% endfor %}
</ul>

<a class="btn btn-primary" href="{% url 'journal:new_topic' %}">Add a new topic</a>
{% endblock content %}
```

`d-flex justify-content-between` puts the topic name on the left and the delete button on the right. `onsubmit="return confirm(...)"` pops up a "Are you sure?" box before a topic (and all its entries) is deleted. This is the answer to Lesson 3's Challenge 1.

### Styling the Topic Template

Now open the `topic.html` file and just as before, either delete all the content and replace it with the new content, or read through the two code blocks and enter the new information by hand. Your choice.

```html
<!-- project_2/journal/templates/journal/topic.html -->
{% extends 'journal/base.html' %}

{% block content %}
<h1 class="mb-5"><span class="current_topic">{{ topic.text }}</span></h1>

<h2 class="h2 mb-3 text-muted">Entries</h2>

<p>
    <a class="btn btn-primary" href="{% url 'journal:new_entry' topic.id %}">Add New Prayer</a>
</p>

<ul class="list-unstyled mb-3">
    {% for entry in entries %}
        <li class="mb-4">
            <p class="date">{{ entry.date_added|date:'M d, Y H:i' }}</p>
            {{ entry.text|linebreaks }}
            <div class="d-flex gap-2">
                <a class="btn btn-secondary" href="{% url 'journal:edit_entry' entry.id %}">Edit</a>
                <form action="{% url 'journal:delete_entry' entry.id %}" method="post">
                    {% csrf_token %}
                    <button type="submit" class="btn btn-warning">Delete</button>
                </form>
            </div>
            <hr />
        </li>
    {% empty %}
        <li>No entries for this prayer topic have been added yet.</li>
    {% endfor %}
</ul>
{% endblock content %}
```

As promised in Lesson 3, the &#x270D; edit icon is now replaced with an **Edit** button. Notice that `{{ entry.text|linebreaks }}` is **not** wrapped in a `<p>`. The `linebreaks` filter already makes its own `<p>` tags, and a paragraph inside a paragraph is not valid HTML. The `<hr />` is now **inside** the `<li>`, because a `<ul>` may only contain `<li>` items.

### Styling the New Topic Template

Again, edit this file as you see fit.

```html
<!-- project_2/journal/templates/journal/new_topic.html -->
{% extends 'journal/base.html' %}

{% block content %}
    <p>What new prayer topic would you like to add?</p>

    <form action="{% url 'journal:new_topic' %}" method="post">
        {% csrf_token %}
        {{ form.as_div }}
        <button class="btn btn-primary mt-3" name="submit">Add Prayer Topic</button>
    </form>
{% endblock content %}
```

### Styling the New Entry Template

Again, edit this file as you see fit.

```html
<!-- project_2/journal/templates/journal/new_entry.html -->
{% extends 'journal/base.html' %}

{% block content %}
<p>
    Current Topic: <a href="{% url 'journal:topic' topic.id %}"><span class="current_topic">{{ topic }}</span></a>
</p>
<p>Add a new entry in your prayer journal</p>
<form class="p-3" action="{% url 'journal:new_entry' topic.id %}" method="post">
    {% csrf_token %}
    {{ form.as_div }}
    <button class="btn btn-primary mt-3" name="submit">Add prayer entry</button>
</form>
{% endblock content %}
```

### Styling the Edit Entry Template

Again, edit this file as you see fit.

```html
<!-- project_2/journal/templates/journal/edit_entry.html -->
{% extends "journal/base.html" %}

{% block content %}
    <p>Current Topic: <a href="{% url 'journal:topic' topic.id %}"><span class="current_topic">{{ topic }}</span></a></p>

    <h2 class="h2 mb-3 text-muted">Edit entry</h2>

    <form action="{% url 'journal:edit_entry' entry.id %}" method="post">
        {% csrf_token %}
        {{ form.as_div }}
        <button class="btn btn-primary mt-3" name="submit">Save changes</button>
    </form>
{% endblock content %}
```

These templates do not need `{% load static %}` because they do not use the `{% static %}` tag themselves. Only `base.html` and `index.html` do.

All of our styling work should now be done! Once all your work is saved :floppy_disk:, restart the server and check out each page by clicking on each link. Try creating a new account with new topics and entries and see how the site feels to you. Modify things anyway you desire! Use the bootstrap site to learn even more and make your online journal even more amazing!

> [!NOTE]
> **Note:** Sometimes after you save all your files, the server needs to be halted and then restarted. Check all your work and steps for typos if it is not working.

## Step 10: Preparing our static files

We now want to make sure our app is ready for deployment. On the live server, the `collectstatic` command gathers **all** static files (ours, Bootstrap's, and the ones Django's admin site uses) into the one `STATIC_ROOT` folder, `staticfiles/`. We will run it for real on PythonAnywhere in Lesson 6. Let's practice it once here to make sure our settings are correct.

In the terminal window, make sure the server is not running, but the virtual environment is running. Type in the following command.

<pre class="console">
(.venv) $ python manage.py collectstatic

<mark>NNN</mark> static files copied to '<mark>...</mark>/project_2/staticfiles'.
</pre>

(Your number may be a little different. It is around 180.) If the `staticfiles` folder already exists, Django first warns that it will overwrite existing files and asks you to type `yes` to continue. Type `yes` and press Enter.

This scans all your apps and folders and copies all static files to the `project_2/staticfiles` folder. Open that folder and make sure that your `css`, `js`, and `resources` folders, plus an `admin` folder, have been copied over.

> [!IMPORTANT]
> **Never edit files inside `staticfiles/`.** It is a copy that `collectstatic` overwrites. Always edit the originals in `static/`. You may delete the whole `staticfiles` folder now; it is not needed while you develop, and we will make a fresh one on the live server.

## Lesson Checkpoint

Before you move on to Lesson 6, make sure **all** of these work:

- [ ] Every page has the navbar with the logo, **Topics**, and either **Log in / Create a new account** or **Hello, name / Log out**.
- [ ] The home page carousel slides and its arrows work.
- [ ] On a narrow window, the &#9776; menu opens and closes.
- [ ] Deleting a topic asks "Delete this topic and ALL of its entries?" first.
- [ ] Edit and Delete buttons work on entries.
- [ ] `python manage.py collectstatic` runs without an error.

## Common Mistakes

> [!WARNING]
> **Common Mistakes (and how to fix them)**
>
> * **The page has no styling at all (plain blue links, plain text).** Bootstrap was copied into the wrong folder. It must be `static/css/bootstrap.min.css`, not `static/bootstrap-5.3.9-dist/css/...`. Open `localhost:8000/static/css/bootstrap.min.css` in your browser to test it.
> * **`TemplateSyntaxError: Invalid block tag ... 'static'. Did you forget to register or load this tag?`** The template uses `{% static %}` but is missing `{% load static %}` (put it right after `{% extends %}`).
> * **The &#9776; menu and the carousel arrows do nothing.** The `<script src="{% static 'js/bootstrap.bundle.min.js' %}">` line is missing or misspelled, or the carousel's `id` does not match `data-bs-target`.
> * **`ImproperlyConfigured: You're using the staticfiles app without having set the required STATIC_ROOT setting`.** Add `STATIC_ROOT = BASE_DIR / 'staticfiles'` (Step 4).
> * **`The STATICFILES_DIRS setting should not contain the STATIC_ROOT setting.`** `STATIC_ROOT` must be `staticfiles`, not `static`.
> * **Your CSS change does not show up.** Hard refresh (`CTRL + SHIFT + R` / `COMMAND + SHIFT + R`), and make sure you edited `static/css/custom.css`, not the copy in `staticfiles/`.
> * **Delete or Log out gives "405 Method Not Allowed".** You turned a POST form back into a link while restyling. Use the templates above.
> * **The slide images are broken.** `slide_1.jpg`, `slide_2.jpg`, and `slide_3.jpg` are not in `static/resources/images/`, or the names have different capital letters (`Slide_1.JPG`). The live server will care about capital letters even if your computer does not.

## Beyond Python

Just as our faith calls us out of darkness into light, 1 Peter 2:9 (NKJV) - "...that you may proclaim the praises of Him who called you out of darkness into His marvelous light;" Tailwind CSS offers another way to style web apps outside Python's realm. Unlike Bootstrap's ready-made components, Tailwind provides small utility classes like `text-blue-500` or `p-4` that you combine to build your own custom, responsive designs. Explore Tailwind to see how utility-first styling can enhance your Django app's look, giving you creative control over every detail.

**Learn More**: [Tailwind CSS Docs](https://tailwindcss.com/docs/installation)

## Challenge

> [!TIP]
> Make a copy of your `project_2` folder before you try a challenge. Lesson 6 assumes your project matches this lesson exactly.

**Challenge 1: Style the Login and Register Pages**

Enhance the `login.html` and `register.html` templates in `accounts/templates/registration/` using Bootstrap's form classes to match the journal's polished look. Add headings, buttons, and spacing to make the forms inviting, reflecting the care we put into our prayers.

**Steps to Guide You**:
1. Open `login.html` and wrap the form in a `div` with `class="container p-4"`.
2. Give the button the `btn btn-primary mt-3` classes.
3. To style the input boxes themselves, add `class="form-control"` to each field. One way: in the register view, loop over `form.fields.values()` and set `field.widget.attrs['class'] = 'form-control'`.
4. Apply similar changes to `register.html`, ensuring consistency.
5. Test by visiting `/accounts/login/` and `/accounts/register/` to check styling.

**Online Search Text**: "Bootstrap 5 form-control" or "Django form widget attrs class"

**Challenge 2: Customize the Carousel**

Personalize the `index.html` carousel by adding captions to each slide, using Bootstrap's `carousel-caption` class. Include short, faith-inspired messages (e.g., "Pray without ceasing. 1 Thessalonians 5:17 (NKJV)") to deepen the journal's spiritual feel.

**Steps to Guide You**:
1. In `journal/templates/journal/index.html`, add a `<div class="carousel-caption">` inside each `carousel-item` with a heading or verse.
2. Style captions in `static/css/custom.css` (e.g., `color: white; text-shadow: 2px 2px black;`).
3. Test by reloading the homepage to ensure captions display clearly.

**Online Search Text**: "Bootstrap carousel caption" or "CSS text shadow"

**Challenge 3: Create a Custom Theme**

Experiment with `custom.css` to create a unique theme for your app, adjusting colors or fonts to reflect your personal style, much like we express faith uniquely. For example, change the navbar's background or button colors to feel more prayerful.

**Steps to Guide You**:
1. Open `static/css/custom.css` and override Bootstrap styles (e.g., `.navbar { background-color: #f0f4f8; }`).
2. Update `.btn-primary` or `.list-group-item` with new colors or hover effects.
3. Preview changes across pages (`topics.html`, `topic.html`) to ensure consistency.
4. Check the Bootstrap docs for color utilities to inspire your theme.

**Online Search Text**: "Bootstrap custom CSS" or "CSS override Bootstrap"

> [!NOTE]
> **Note:** Save :floppy_disk: your work frequently, as CSS changes can be tricky to debug. Trial and error will help you craft a beautiful app!

## Summary

In this lesson, we transformed our prayer journal app's appearance with Bootstrap, making it as inviting as the virtues Christ adorns us with through faith (Colossians 3:12). We integrated Bootstrap's CSS and JavaScript, revamped templates like `base.html` and `index.html` with navigation bars and carousels, and applied custom styles via `custom.css` for a personal touch. We set `STATIC_ROOT` and practiced `collectstatic`, so our app is deployment-ready, blending beauty and functionality for a seamless user experience.

**Projected Lesson Read Time: Relative to the student.**

&#169; 2025 LogosTeach - All Rights Reserved.
