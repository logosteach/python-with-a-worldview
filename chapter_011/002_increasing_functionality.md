---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-11-22
chapter_number: 11
lesson_number: 2
lesson_title: Increasing Functionality
---

# Increasing Functionality

> [!NOTE]
> **Note:** Make sure to try each of these code snippets below on your own. Don't just read. Do! You will learn more from typing the code and making mistakes along the way than you will from just reading.

> [!IMPORTANT]
> **Updated Lesson (November 2026).** Tested with **Python 3.13** and **Django 5.2 LTS**. This lesson starts exactly where [Lesson 1](001_getting_started.md) ended. If the textbook and this page disagree, follow this page.

## Lesson Outline

- [Increasing Functionality](#increasing-functionality)
  - [Lesson Outline](#lesson-outline)
  - [Introduction](#introduction)
  - [What You Will Build In This Lesson](#what-you-will-build-in-this-lesson)
  - [Step 1: Forms](#step-1-forms)
  - [Step 2: Adding New Topics](#step-2-adding-new-topics)
    - [The New Topic URL Pattern](#the-new-topic-url-pattern)
    - [The New Topic View Function](#the-new-topic-view-function)
    - [GET and POST Requests](#get-and-post-requests)
    - [The New Topic Template](#the-new-topic-template)
    - [Linking To The New Topic Page](#linking-to-the-new-topic-page)
    - [Viewing The Results](#viewing-the-results)
  - [Step 3: Adding New Entries](#step-3-adding-new-entries)
    - [The New Entry URL](#the-new-entry-url)
    - [The New Entry View Function](#the-new-entry-view-function)
    - [The New Entry Template](#the-new-entry-template)
    - [Linking To The New Entry Page](#linking-to-the-new-entry-page)
    - [Viewing The Results Again](#viewing-the-results-again)
  - [Step 4: Editing Entries](#step-4-editing-entries)
    - [The Edit Entry URL](#the-edit-entry-url)
    - [The Edit Entry View Function](#the-edit-entry-view-function)
    - [The Edit Entry Template](#the-edit-entry-template)
    - [Linking To The Edit Entry Page](#linking-to-the-edit-entry-page)
    - [Viewing The Results Even Again](#viewing-the-results-even-again)
  - [Lesson Checkpoint](#lesson-checkpoint)
  - [Common Mistakes](#common-mistakes)
  - [Beyond Python](#beyond-python)
  - [Challenges](#challenges)
    - [Priority Field for Entries](#priority-field-for-entries)
    - [Custom Prayer Styling](#custom-prayer-styling)
    - [Entry Count Display](#entry-count-display)
  - [Summary](#summary)

## Introduction

Acts 11:18 (NKJV) - When they heard these things they became silent; and they glorified God, saying, _"Then God has also granted to the Gentiles repentance to life."_

In the Christian life there will be times when what we thought was true about God and our Lord Jesus Christ is either incorrect, or did not even begin to scratch the surface of what we thought we knew. When these times come, and if we are in Christ they will come, it is important for each of us to have a humble and teachable spirit so that we might _update_ our understanding so that it aligns with scripture. Scripture is the ultimate and final authority on what we believe about God. I think one of the best places to see where such an event of this divine _update_ occurs is in the 10<sup>th</sup> and 11<sup>th</sup> chapters of the book of Acts. After his vision of the animals descending and ascending on a sheet to heaven, Peter is called to minister the gospel to Gentiles. When the Gentiles are saved, he reports back to the church. The church is silenced, but also praises God that His plan of salvation was even bigger than they first supposed.

Imagine a webpage listing God's call to all people, like this sample HTML (not used in our app.)

```html
<li><a href="{% url 'salvation:jew_and_gentile' person %}">
    People God is calling to salvation
</a></li>
```

Just as the early church, by God's grace, had their understanding of living out the gospel of Christ expanded and placed into practice, we will grow our journal by adding features to create and edit content.

In this lesson, we will continue building our app's functionality. In the previous lesson we created a page where we could see the topics that we created. Now, we are going to add in the ability to create new topics, create entries for those topics and even edit those entries once they are created. Let's get started!

> [!NOTE]
> :floppy_disk: **Note:** There is going to be a lot of file updating and editing in this lesson. Please make sure to save all your work after you have created new content or made any changes before you proceed to the next step.

## What You Will Build In This Lesson

By the end of this lesson your prayer journal will have:

1. An **Add a new prayer topic** page (a form) linked from the topics page.
2. An **Add a new prayer entry** page for each topic.
3. An **Edit entry** page so you can change an entry after you write it.

You will practice the same **URL -> View -> Template** pattern three more times, and you will learn the difference between **GET** and **POST** requests.

> [!TIP]
> **Before you start:** open your `project_2` folder in VS Code, open a terminal, and make sure your virtual environment is active. You should see `(.venv)` at the start of your prompt. If not, see Lesson 1, Step 5.

## Step 1: Forms

Whenever you add information into a webpage, that data is submitted through an HTML form. Django can build these forms for us from our models. We do this with Python classes called **ModelForms**. Interestingly enough, the only content these classes will need is _meta_ information describing which model and which fields the form is supposed to handle. Create a `forms.py` file in the `journal` app folder of your project. This new file you create should be at the same hierarchical level as `views.py` and `urls.py`.

Create a new file: `project_2/journal/forms.py`. Then enter the code below into this file.

```python
# project_2/journal/forms.py
# All this content is NEW !
from django import forms

from .models import Topic, Entry


class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['text']
        labels = {'text': ''}


class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['text']
        labels = {'text': ''}
        widgets = {'text': forms.Textarea(attrs={'cols': 80})}
```

The `model` tells Django which model the form is built from. The `fields` list specifies which model fields (e.g., `text`) the form includes. The `labels` dictionary sets field labels; `{'text': ''}` removes the label for a cleaner look.

The `EntryForm` has one more attribute than the `TopicForm`. This is because we need a large textbox/textarea where we type our journal data into. This is also a dictionary that is named _widgets_. A **widget** is how Django draws a field in HTML. `forms.Textarea(attrs={'cols': 80})` makes the `text` field a textarea that is 80 columns wide for longer prayers.

If you want to learn more about widgets, click here! [Django Widgets](https://docs.djangoproject.com/en/5.2/ref/forms/widgets/)

## Step 2: Adding New Topics

### The New Topic URL Pattern

Next, we want the ability to click on a link which will take us to a page where we can create a new topic for our prayer journal. We will follow the same pattern that we learned in the previous lesson. URL, View, Template.

Open the `journal/urls.py` file. Add in the new line at the end of the `urlpatterns` list.

```python
# project_2/journal/urls.py
# --- snip ---
urlpatterns = [
    # --- snip ---
    # A page for a specific topic
    path('topics/<int:topic_id>/', views.topic, name='topic'),
    # Create a new prayer topic
    path('new_topic/', views.new_topic, name='new_topic'),  # NEW !
]
```

### The New Topic View Function

Next, open your `journal/views.py` file. Update the import lines at the top, and then add in the new view/function at the bottom.

```python
# project_2/journal/views.py
from django.shortcuts import render, redirect, get_object_or_404  # NEW redirect function

from .models import Topic
from .forms import TopicForm, EntryForm  # NEW !

# --- snip ---

# This function is all NEW !
def new_topic(request):
    """Allow user to add a new prayer topic."""
    if request.method != 'POST':
        # No data submitted; create a blank form for a GET request.
        form = TopicForm()
    else:
        # POST data submitted; process the data.
        form = TopicForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('journal:topics')

    # Display a blank or invalid form.
    context = {'form': form}
    return render(request, 'journal/new_topic.html', context)
```

In our first import we also include the `redirect` function. A `redirect` is exactly as it sounds. If the user has typed in the text for the new topic, then save the data to our database and redirect or return to the topics page and we will see our brand new topic created.

Also, we include both `TopicForm` and `EntryForm`, even though right now we are only focused on creating a new topic. Including `EntryForm` now will save us from importing it later.

The code block in this view follows the following logic.

<pre class="console">
IF the request is not a POST request (i.e., it is a GET request):
    create a blank form for the user to type in.
ELSE it is a POST request, so the user has typed in the new topic data:
    create the form instance with the submitted data
    check for validity (does the form follow our rules?)
    IF it is valid:
        save the form
        redirect to the topics page
Display the page (a blank form, or the form with error messages)
</pre>

Notice the last two lines are **not** inside the `else` block. If the form is not valid, the view falls through to the bottom and shows the form again, this time with error messages, so the user can fix them.

### GET and POST Requests

There are two types of requests we will be working with in this project. They are, GET and POST. When the user wants to view information on a page that comes from a server, the browser sends a GET request. If the user wants to submit information to a server via a form and then hits a submit button of some kind, the browser sends a POST request.

Initially, when your user clicks on the `Add a new prayer topic` link, this will send a GET request to our server and a blank form will be created for our user to type in the new topic data.

Once the user has typed in this new topic data, they click the submit button, and the browser sends a POST request with the data.

This is why the `else` block of our code above has more to do than the `if` block. We need to create an instance of the form, check it for data validity, save it, and then redirect our user back to the topics page so they can see their new prayer topic.

### The New Topic Template

Next we create the template file that defines the structure of our new topic creation page. Create a new file named `new_topic.html` in your `journal/templates/journal` folder.

```html
<!-- project_2/journal/templates/journal/new_topic.html -->
<!-- All this content is NEW ! -->
{% extends 'journal/base.html' %}

{% block content %}
    <p>Add A New Prayer Topic</p>

    <form action="{% url 'journal:new_topic' %}" method="post">
        {% csrf_token %}
        {{ form.as_div }}
        <button name="submit">Add Prayer Topic</button>
    </form>

{% endblock content %}
```

The `{% csrf_token %}` tag adds a security token to verify that form submissions come from your own site, not a malicious one. Think of it as a secret handshake between your browser and the server. **Every** form that uses `method="post"` needs this tag, or Django will refuse it with a "403 Forbidden" error.

For a more detailed explanation on the `csrf_token` click this link! [Django: Cross Site Request Forgery protection](https://docs.djangoproject.com/en/5.2/ref/csrf/)

`{{ form.as_div }}` renders the form fields within HTML `<div>` tags for styling. Click here for more information on the HTML `div` tag. [What is the \<div> tag?](https://www.w3schools.com/Tags/tag_div.asp)

`<button name="submit">button text</button>` creates the HTML button for submitting the form data to the server. Once this button is pressed, the POST request is sent to the server.

### Linking To The New Topic Page

Now we add in a link on the topics page that the user can click on to create a new topic.

```html
<!-- project_2/journal/templates/journal/topics.html -->
{% extends 'journal/base.html' %}

{% block content %}

<p>Prayer Topics</p>

<ul>
    <!-- snip -->
</ul>

<a href="{% url 'journal:new_topic' %}">Add a new prayer topic</a>  <!-- NEW ! -->

{% endblock content %}
```

### Viewing The Results

Ensure all files are saved, then run the server with: `(.venv) $ python manage.py runserver`

This is what the results should look like.

![new topic link](images/create_new_topic_link.png)

*We now have a link that will take us to our form page to enter in a new topic.*

![enter new topic](images/create_new_topic_form.png)

*Enter a new topic idea and then hit the 'Add Prayer Topic' button.*

> [!TIP]
> **Checkpoint:** After you click **Add Prayer Topic**, you should land back on the topics page and see your new topic in the list. Try clicking the button with the box empty. You should see "This field is required." That is the form validation at work.

## Step 3: Adding New Entries

### The New Entry URL

Now we want the ability to create new entries and yes, even edit them after we have created them. Let's begin with the new entry URL pattern.

```python
# project_2/journal/urls.py
urlpatterns = [
    # --- snip ---
    # Page for adding a new entry.
    path('new_entry/<int:topic_id>/', views.new_entry, name='new_entry'),  # NEW !
]
```

### The New Entry View Function

Do you recall how the `EntryForm` was different from the `TopicForm`? It has a textarea where the user can type in multiple paragraphs if they choose for their entry. Open the `journal/views.py` file and enter in the new view/function below.

```python
# project_2/journal/views.py
# --- snip ---
# This function is all NEW !
def new_entry(request, topic_id):
    """Add a new prayer entry for a specific topic."""
    topic = get_object_or_404(Topic, id=topic_id)

    if request.method != 'POST':
        # Nothing submitted by user. Create a blank form.
        form = EntryForm()
    else:
        # POST data submitted; process data.
        form = EntryForm(data=request.POST)
        if form.is_valid():
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()
            return redirect('journal:topic', topic_id=topic_id)

    # Display a blank or invalid form.
    context = {'topic': topic, 'form': form}
    return render(request, 'journal/new_entry.html', context)
```

Most of the code above is familiar to things we have done before but there is at least one line which looks new to our eyes.

`new_entry = form.save(commit=False)` builds a new `Entry` object from the form, but does **not** save it to the database yet. Why? Because our form only has the `text` field, and every entry must also belong to a topic. If we tried to save it right away, the database would refuse it because the `topic` is missing. So we:

1. Build the entry without saving it (`commit=False`).
2. Fill in the missing data ourselves (`new_entry.topic = topic`).
3. Save it for real (`new_entry.save()`).

You will use this `commit=False` pattern any time a form does not contain every piece of information the database needs.

`redirect('journal:topic', topic_id=topic_id)` sends the user back to the page for this topic, so they can see the entry they just wrote.

### The New Entry Template

Now it is time to create the template for our new_entry view. Create the template file `new_entry.html` in the `journal/templates/journal` folder.

```html
<!-- project_2/journal/templates/journal/new_entry.html -->
<!-- All this content is NEW ! -->
{% extends 'journal/base.html' %}

{% block content %}

<p>
    <a href="{% url 'journal:topic' topic.id %}">{{ topic }}</a>
</p>
<p>Add a new entry in your prayer journal</p>
<form action="{% url 'journal:new_entry' topic.id %}" method="post">
    {% csrf_token %}
    {{ form.as_div }}
    <button name="submit">Add prayer entry</button>
</form>

{% endblock content %}
```

The form's `action` needs the topic's id, `{% url 'journal:new_entry' topic.id %}`, because our URL pattern `new_entry/<int:topic_id>/` requires a number.

### Linking To The New Entry Page

Finally, we create a link in `topic.html` that allows us to create any new entries there. Add the new paragraph with the link just above the `<ul>`.

```html
<!-- project_2/journal/templates/journal/topic.html -->
{% extends 'journal/base.html' %}

{% block content %}
<p>Prayer Topic: {{ topic.text }}</p>

<p>Entries</p>

<p>  <!-- NEW ! -->
    <a href="{% url 'journal:new_entry' topic.id %}">Add a new prayer entry in your journal</a>  <!-- NEW ! -->
</p>  <!-- NEW ! -->
<ul>
    <!-- snip -->
</ul>
{% endblock content %}
```

### Viewing The Results Again

After saving all your work, run the server again, open one of your topics and click on the `Add a new prayer entry in your journal` link.

![new entry link](images/add_new_entry_link.png)

*We now have a link to create a new entry for our prayer topic.*

![adding new entry text](images/add_new_entry_textarea.png)

*Type in the content of your prayer request and then hit the button to submit the content to the database.*

> [!TIP]
> **Checkpoint:** After you click **Add prayer entry**, you should return to the topic page with your new entry at the top of the list (newest first).

> [!NOTE]
> **Is the time on your entry wrong?** Django stores times in UTC and, by default, also displays them in UTC (`TIME_ZONE = 'UTC'` in `settings.py`). To show your local time, change that line to your time zone, for example `TIME_ZONE = 'America/New_York'` or `TIME_ZONE = 'America/Chicago'`. Here is a [list of time zone names](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones).

## Step 4: Editing Entries

### The Edit Entry URL

Now what if we want to go back to an entry that we have already created and edit that entry? This is the new feature that we will code for next. Open the `journal/urls.py` file. Make the following addition.

```python
# project_2/journal/urls.py
urlpatterns = [
    # --- snip ---
    # Page for editing an entry.
    path('edit_entry/<int:entry_id>/', views.edit_entry, name='edit_entry'),  # NEW !
]
```

### The Edit Entry View Function

Now it is time for the view function. Open the `journal/views.py` file and add in the following view. Do not forget to add the `Entry` model into the import statement at the top of the file!

```python
# project_2/journal/views.py
# --- snip ---
from .models import Topic, Entry  # NEW Entry model update.
# --- snip ---

# This view is all NEW !
def edit_entry(request, entry_id):
    """Edit an existing entry."""
    entry = get_object_or_404(Entry, id=entry_id)
    topic = entry.topic

    if request.method != 'POST':
        # Initial request; pre-fill form with current entry.
        form = EntryForm(instance=entry)
    else:
        # POST data submitted; process data.
        form = EntryForm(instance=entry, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('journal:topic', topic_id=topic.id)

    context = {'entry': entry, 'topic': topic, 'form': form}
    return render(request, 'journal/edit_entry.html', context)
```

`instance=entry` is the important new piece. On a GET request, it fills the form with the entry's current text so the user can change it. On a POST request, `instance=entry` tells Django to **update this entry** instead of creating a brand new one.

### The Edit Entry Template

Time for the edit_entry template. In the `journal/templates/journal` folder create a new `edit_entry.html` file.

```html
<!-- project_2/journal/templates/journal/edit_entry.html -->
<!-- All this content is NEW ! -->
{% extends "journal/base.html" %}

{% block content %}

    <p><a href="{% url 'journal:topic' topic.id %}">{{ topic }}</a></p>

    <h2>Edit entry</h2>

    <form action="{% url 'journal:edit_entry' entry.id %}" method="post">
        {% csrf_token %}
        {{ form.as_div }}
        <button name="submit">Save changes</button>
    </form>

{% endblock content %}
```

### Linking To The Edit Entry Page

Next, create the link for the user to click on if they want to edit their entry. The main content you will be changing here is the for loop itself in the `topic.html` page. Re-write this for loop to reflect the code you see in the next block.

```html
<!-- project_2/journal/templates/journal/topic.html -->
<!-- snip -->
<ul>
    {% for entry in entries %}
    <li>
        <p>{{ entry.date_added|date:'M d, Y H:i' }}</p>
        <p>{{ entry.text|linebreaks }}</p>
        <p>  <!-- NEW ! -->
            <a href="{% url 'journal:edit_entry' entry.id %}">Edit entry</a>  <!-- NEW ! -->
        </p>  <!-- NEW ! -->
    </li>
    {% empty %}
        <li>No entries for this prayer topic have been added yet.</li>
    {% endfor %}
</ul>
{% endblock content %}
```

:floppy_disk: Save all your work before moving on.

### Viewing The Results Even Again

Now run the server if you need to and try to edit one of your entries.

![edit entry page](images/edit_entry.png)

*The edit page opens with your entry's current text already filled in.*

## Lesson Checkpoint

Before you move on to Lesson 3, make sure **all** of these work:

- [ ] The topics page has an **Add a new prayer topic** link, and adding a topic returns you to the list with the new topic showing.
- [ ] Each topic page has an **Add a new prayer entry** link, and the new entry shows at the top.
- [ ] Each entry has an **Edit entry** link, and saving changes updates the entry (it does not create a second copy).
- [ ] Submitting an empty form shows "This field is required."

Your `journal` app should now contain these files:

<pre class="console">
journal/
├── templates/journal/
│   ├── base.html
│   ├── edit_entry.html   # NEW !
│   ├── index.html
│   ├── new_entry.html    # NEW !
│   ├── new_topic.html    # NEW !
│   ├── topic.html
│   └── topics.html
├── forms.py              # NEW !
├── models.py
├── urls.py
└── views.py
</pre>

## Common Mistakes

> [!WARNING]
> **Common Mistakes (and how to fix them)**
>
> * **"Forbidden (403) CSRF verification failed."** The `{% csrf_token %}` tag is missing from inside the `<form>` tag.
> * **`NameError: name 'TopicForm' is not defined`** (or `redirect`, `Entry`, `get_object_or_404`). An import line at the top of `views.py` is missing or misspelled.
> * **`NoReverseMatch` ... `'new_entry' with no arguments not found`.** You wrote `{% url 'journal:new_entry' %}` without `topic.id`. URLs with `<int:...>` in them need the number.
> * **Nothing happens / the page just reloads after you submit.** The form's `method` is not `"post"`, or the `action` points to the wrong URL.
> * **`IntegrityError: NOT NULL constraint failed: journal_entry.topic_id`.** You called `form.save()` instead of `form.save(commit=False)`, then setting the topic, then `new_entry.save()`.
> * **Editing creates a second entry instead of changing the first.** You left out `instance=entry` in the POST branch of `edit_entry`.
> * **`The view journal.views.new_topic didn't return an HttpResponse object.`** The last two lines (`context = ...` and `return render(...)`) are indented inside the `else` block. They belong at the level of the `if`.
> * **The entry's time is hours off.** See the `TIME_ZONE` note in Step 3.

## Beyond Python

Psalm 34:17 (NKJV) - "The righteous cry out, and the LORD hears, And delivers them out of all their troubles."

Many times we seek swift answers to our prayers. While this is not always the reality, the Lord does sometimes answer in this way. The answer will come, but it will be in His timing. Not ours. Web pages, on the other hand, _should_ always respond instantly to users enhancing their experience. Explore JavaScript to make your prayer journal interactive without Python. Visit [MDN Web Docs: JavaScript](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting) to add features like live form validation. Start with [What is JavaScript?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/What_is_JavaScript) and try [Client-side Form Validation](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation) to ensure prayer entries are complete before submission, creating a seamless experience like God's attentive ear.

## Challenges

Proverbs 4:7 (NKJV) - "Wisdom is the principal thing; Therefore get wisdom. And in all your getting, get understanding."

Deepen your skills with these challenges, crafted to enhance our prayer journal and glorify God through your work. Choose one or try all three!

> [!TIP]
> Make a copy of your `project_2` folder before you try a challenge. Lesson 3 assumes your project matches this lesson exactly.

### Priority Field for Entries

Add a `priority` field to mark entries as "High" or "Low" priority, reflecting urgent prayers (Philippians 4:6).

**Tasks**:
1. Update `Entry` in `journal/models.py` with a `priority` field.
2. Run `makemigrations` and `migrate`.
3. Modify `EntryForm` in `forms.py` to include `priority` in its `fields` list. (A field with `choices` automatically shows as a dropdown.)
4. Check that `new_entry.html` and `edit_entry.html` now show the dropdown.
5. Display priority in `topic.html` with `{{ entry.get_priority_display }}`.

**Hint**: Use `models.CharField(max_length=4, choices=[('HIGH', 'High'), ('LOW', 'Low')], default='LOW')`. See [Django's choices](https://docs.djangoproject.com/en/5.2/ref/models/fields/#choices).

### Custom Prayer Styling

Style the journal with custom CSS, like a crafted offering (Exodus 35:5), without Bootstrap.

**Tasks**:
1. Create `static/css/prayer.css`.
2. Load it in `base.html` (remember `{% load static %}` is already at the top).
3. Style the homepage, topics, and entries (e.g., colors, fonts).
4. Test across pages.

**Hint**: Use `<link rel="stylesheet" href="{% static 'css/prayer.css' %}">`. Try [MDN CSS styling basics](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics).

### Entry Count Display

Show the number of entries per topic on the topics page, tracking your prayers' growth.

**Tasks**:
1. Update the topics view in `views.py` to include entry counts.
2. Modify `topics.html` to display counts beside each topic.
3. Test with multiple entries.

**Hint**: Add `from django.db.models import Count` and use `Topic.objects.annotate(num_entries=Count('entry')).order_by('date_added')`. Then show `{{ topic.num_entries }}` in the template. See [Django's aggregation](https://docs.djangoproject.com/en/5.2/topics/db/aggregation/).

## Summary

Acts 11:18 (NKJV) - "Then God has also granted to the Gentiles repentance to life."

In this lesson, we learned to enhance our prayer journal app with new features, growing our skills like the early church grew in understanding (Acts 11:18). Specifically, we mastered:

- Creating forms with `ModelForm` to submit topics and entries.
- Using widgets, like textareas, to customize form inputs.
- Following the URL/View/Template pattern to build new pages.
- Handling GET requests to load forms and POST requests to save data.
- Using `commit=False` to add missing data before saving.
- Securing forms with CSRF tokens to protect user submissions.
- Adding new topics and entries, and editing existing entries.
- Linking pages for easy navigation with dynamic URLs.

**Projected Lesson Read Time: Relative to the student.**

&#169; 2025 LogosTeach - All Rights Reserved.
