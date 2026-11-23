---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-11-22
chapter_number: 11
lesson_number: 3
lesson_title: Deletions and HTML Entities
---

# Deletions and HTML Entities

> [!NOTE]
> **Note:** Make sure to try each of these code snippets below on your own. Don't just read. Do! You will learn more from typing the code and making mistakes along the way than you will from just reading.

> [!IMPORTANT]
> **Updated Lesson (November 2026).** Tested with **Python 3.13** and **Django 5.2 LTS**. This lesson starts exactly where [Lesson 2](002_increasing_functionality.md) ended. **Big change from the textbook:** deleting now uses a small form that sends a POST request instead of a plain link. The reason is explained in Step 2. If the textbook and this page disagree, follow this page.

## Lesson Outline

- [Deletions and HTML Entities](#deletions-and-html-entities)
  - [Lesson Outline](#lesson-outline)
  - [Introduction](#introduction)
  - [What you will learn](#what-you-will-learn)
  - [Step 1: Deletion URLs](#step-1-deletion-urls)
  - [Step 2: Delete entry and delete topic view functions](#step-2-delete-entry-and-delete-topic-view-functions)
  - [Step 3: Adding in the delete buttons](#step-3-adding-in-the-delete-buttons)
  - [Step 4: See the results](#step-4-see-the-results)
  - [Lesson Checkpoint](#lesson-checkpoint)
  - [Common Mistakes](#common-mistakes)
  - [Beyond Python](#beyond-python)
  - [Challenge](#challenge)
  - [Summary](#summary)

## Introduction

1 Peter 2:1-3 (NKJV) - "Therefore, laying aside all malice, all deceit, hypocrisy, envy, and all evil speaking, as newborn babes, desire the pure milk of the word, that you may grow thereby, if indeed you have tasted that the Lord is gracious."

The Christian life is not only a life of addition, becoming a new creation in Christ, but also one of deletion, as noted in 1 Peter 2:1-3. Before Christ, we have all the baggage of our former lives and thinking. In Christ, He molds us and encourages us to put off the old habits and ways of living that hinder our growth in Him.

> [!NOTE]
> **Note:** There is going to be a lot of file updating and editing in this lesson. Please make sure to save :floppy_disk: all your work after you have created new content or made any changes before you proceed to the next step.

## What you will learn

In this lesson we are going to add in two more elements of functionality. We are going to give our user the ability to delete topics and entries. When a topic is deleted, then all of its corresponding entries are also deleted. This is because when we defined our `Entry` model at the beginning, we also attached it to the topic using the following code line `topic = models.ForeignKey(Topic, on_delete=models.CASCADE)`

The `on_delete=models.CASCADE` setting ensures that when a topic is deleted, all related entries are automatically removed from the database, maintaining data consistency.

HTML entities are special codes that represent characters or symbols not easily typed on a keyboard, such as `&#169;` for &#169; or `&#x2421;` for a delete symbol. Most web browsers support these codes, making them ideal for adding visual elements like icons.[^1]

There are two basic places at this time that I like to go to when looking up new HTML entities I want to use.

* [https://www.compart.com/en/unicode/html](https://www.compart.com/en/unicode/html)
* [https://www.toptal.com/designers/htmlarrows/symbols/](https://www.toptal.com/designers/htmlarrows/symbols/)

The entities we will use in this lesson are: `&#x2421;` = ![delete icon](images/delete_icon.png) which we will use for our _delete_ icon and `&#x270D;` = ![edit icon](images/edit_icon.png) which we will use for our _edit_ icon.

> [!NOTE]
> **Note:** In a later lesson, we will keep the delete icon from this lesson, but replace the edit icon with text. Be prepared for this.

> [!NOTE]
> **Note:** The appearance of HTML entities like ![delete icon](images/delete_icon.png) may vary slightly depending on the browser or system font. You can test how HTML entities look in various browsers like Chrome, Firefox, Safari, Edge, DuckDuckGo, Brave, and many more!

## Step 1: Deletion URLs

Open the `journal/urls.py` file and add in the following paths at the end of the `urlpatterns` list.

```python
# project_2/journal/urls.py
urlpatterns = [
    # --- snip ---
    # Delete an entry
    path('delete_entry/<int:entry_id>/', views.delete_entry, name='delete_entry'),  # NEW !
    # Delete a topic
    path('delete_topic/<int:topic_id>/', views.delete_topic, name='delete_topic'),  # NEW !
]
```

Next, we create our views.

## Step 2: Delete entry and delete topic view functions

Next, open the `journal/views.py` file. Add one new import line at the top, and then add the two new views at the bottom.

```python
# project_2/journal/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST  # NEW !
# --- snip ---

# These two views are NEW !
@require_POST
def delete_entry(request, entry_id):
    """Delete an entry."""
    entry = get_object_or_404(Entry, id=entry_id)
    topic = entry.topic
    entry.delete()
    return redirect('journal:topic', topic_id=topic.id)


@require_POST
def delete_topic(request, topic_id):
    """Delete a topic and all of its entries."""
    topic = get_object_or_404(Topic, id=topic_id)
    topic.delete()
    return redirect('journal:topics')
```

Notice that each view/function only uses a `redirect` and not a `render`. Why? We use redirect instead of render because we don't need to display a new page after deletion. Instead, we send the user back to the topic or topics page, making the deletion feel seamless.

**What is `@require_POST`?** The line that starts with `@` is called a **decorator**. It wraps the function underneath it with extra rules. `@require_POST` means _"this view only accepts POST requests."_ If someone just visits the address in their browser (a GET request), Django answers with "405 Method Not Allowed" and nothing is deleted.

> [!IMPORTANT]
> **Why not just use a link to delete?** Remember from Lesson 2: GET requests are for _looking_ at pages, POST requests are for _changing_ data. Browsers, browser extensions, and even search engines sometimes visit links ahead of time to make pages load faster. If deleting happened with a plain link (a GET request), one of those "helpful" visits could erase a prayer topic without anyone clicking anything. A POST form also lets Django protect the delete with the `{% csrf_token %}` secret handshake.

## Step 3: Adding in the delete buttons

Because deleting must be a POST request, each delete icon will be a tiny `<form>` with one button inside it, instead of a link.

Open the `journal/templates/journal/topic.html` file and edit the links section in the for loop to reflect the following changes. Pay close attention to the part that is new and the parts that are old or need replacing.

```html
<!-- project_2/journal/templates/journal/topic.html -->
<!-- snip -->
{% for entry in entries %}
    <li>
        <p>{{ entry.date_added|date:'M d, Y H:i' }}</p>
        <p>{{ entry.text|linebreaks }}</p>
        <!-- NEW !: Begins here (replaces the old "Edit entry" paragraph) -->
        <p>
            <a href="{% url 'journal:edit_entry' entry.id %}" aria-label="Edit entry">&#x270D;</a>
        </p>
        <form action="{% url 'journal:delete_entry' entry.id %}" method="post">
            {% csrf_token %}
            <button type="submit" aria-label="Delete entry">&#x2421;</button>
        </form>
        <!-- NEW !: Ends here -->
    </li>
{% empty %}
    <li>No entries for this prayer topic have been added yet.</li>
{% endfor %}
<!-- snip -->
```

Now open the `journal/templates/journal/topics.html` file and edit the list item to reflect the following changes.

```html
<!-- project_2/journal/templates/journal/topics.html -->
<!-- snip -->
{% for topic in topics %}
    <li>
        <a href="{% url 'journal:topic' topic.id %}">{{ topic.text }}</a>
        <!-- NEW !: Begins here -->
        <form action="{% url 'journal:delete_topic' topic.id %}" method="post" style="display: inline;">
            {% csrf_token %}
            <button type="submit" aria-label="Delete topic">&#x2421;</button>
        </form>
        <!-- NEW !: Ends here -->
    </li>
{% empty %}
    <li>No prayer topics have been added yet.</li>
{% endfor %}
<!-- snip -->
```

The `style="display: inline;"` keeps the delete button on the same line as the topic's name. The `aria-label` attribute tells screen readers what an icon-only button does, since a person who cannot see the screen cannot see the &#x2421; symbol.

## Step 4: See the results

After saving your work and checking for typos, run the server. You should now have an edit icon and a delete button for each entry, and a delete button for each topic.

![edit delete links](images/edit_delete_links.png)

_The textbook's screenshot. Your delete icons will look like small buttons because they are now forms._

> [!TIP]
> **Checkpoint:** Create a test topic with one entry. Delete the entry, then delete the topic. Both should disappear. Now type `localhost:8000/delete_topic/1/` straight into the address bar. The browser shows a blank page, the server terminal prints `Method Not Allowed (GET): /delete_topic/1/`, and nothing is deleted. That is `@require_POST` protecting you.

## Lesson Checkpoint

Before you move on to Lesson 4, make sure **all** of these work:

- [ ] Each entry has a &#x270D; edit link and a &#x2421; delete button.
- [ ] Each topic on the topics page has a &#x2421; delete button.
- [ ] Deleting a topic also removes all of its entries.
- [ ] Visiting a delete address directly in the browser does **not** delete anything.

## Common Mistakes

> [!WARNING]
> **Common Mistakes (and how to fix them)**
>
> * **"Forbidden (403) CSRF verification failed."** Each delete `<form>` needs its own `{% csrf_token %}`.
> * **Clicking delete shows a blank page and the server says `405 Method Not Allowed`.** Your template still uses an `<a href=...>` link for delete. Change it to the `<form method="post">` shown above.
> * **`NameError: name 'require_POST' is not defined`.** Add `from django.views.decorators.http import require_POST` at the top of `views.py`.
> * **The decorator is in the wrong place.** `@require_POST` must be on the line **directly above** `def`, with nothing in between.
> * **The icon shows as a small empty box.** Your computer's font does not have that symbol. Try a different entity, or use plain text like "Delete."
> * **You see the text `&#x2421;` instead of the symbol.** Check that the code starts with `&#x` and ends with `;`.

## Beyond Python

Get ready to supercharge your web development with Node.js, the electrifying JavaScript-based powerhouse! Node.js lets you run JavaScript outside the browser, on a server, so you can craft lightning-fast, server-side applications with the same language you use for web pages. Despite the similar names, JavaScript is not related to Java; the name was mostly a marketing choice in the 1990s. If you already know Python, many ideas (variables, loops, functions) will feel familiar. Dive into the thrilling world of Node.js and unleash your coding potential!

Kickstart your adventure with this link: [https://www.w3schools.com/nodejs/](https://www.w3schools.com/nodejs/)

## Challenge

**Challenge 1:** Confirmation popup

Add a confirmation popup that warns the user, "This action cannot be undone," before deleting a topic or entry. The user should have the option to cancel or proceed with the deletion. Hint: You can use JavaScript's `confirm()` function on the delete **form**, like this:

```html
<form action="{% url 'journal:delete_entry' entry.id %}" method="post"
      onsubmit="return confirm('This action cannot be undone.');">
```

Online Search Text: "JavaScript confirm dialog Django" or "Django template delete confirmation"

**Challenge 2:** Edit a Topic

Currently, users can edit entries, but not topics. Enhance the journal app by adding the ability to edit a topic's text. Create a new URL pattern in `journal/urls.py`, a view function in `journal/views.py` to handle the editing logic, and a template in `journal/templates/journal/edit_topic.html` to display a form for updating the topic's text. Ensure the form redirects back to the topic's page after saving changes, preserving the user's workflow.

Steps to Guide You:

* Define a URL path like `path('edit_topic/<int:topic_id>/', views.edit_topic, name='edit_topic')`.
* Create a view that retrieves the topic, processes a form (similar to `edit_entry`), and saves changes.
* Design a simple template with a form containing the topic's current text, pre-filled for editing.
* Add an edit link with the &#x270D; icon (`&#x270D;`) next to each topic in `topics.html`.

Online Search Text: "Django model form update" or "Django edit object template"

*Hint: You already made a `TopicForm` in `forms.py` in Lesson 2. Use it with `instance=topic`, just like `EntryForm(instance=entry)`.*

**Challenge 3:** Find and Apply File and Folder HTML Entities

Research HTML entities for a file icon (e.g., &#x1F4BE;) and a folder icon (e.g., &#x1F4C1;) to enhance the journal app's interface. Once identified, propose where these icons could be used in the app (e.g., next to a "Save" button or a topic list). Share the entity codes (e.g., `&#x1F4BE;` for &#x1F4BE;) and explain your choice of placement to improve the user experience.

Steps to Guide You:

* Visit sites like compart.com or toptal.com to find Unicode or HTML entity codes for file and folder icons.
* Test the entities in your browser to ensure they render clearly across devices.
* Suggest a specific location in `topics.html` or `topic.html` (e.g., on the "Save changes" button in `edit_entry.html`).
* Consider accessibility by adding `aria-label` attributes so screen readers describe each icon's purpose.

Online Search Text: "HTML entity file icon" or "Unicode folder symbol"

## Summary

In this lesson, we enhanced our Django journal app by adding functionality to delete topics and entries, streamlining the user experience. We created URL patterns in `journal/urls.py` to map deletion requests, implemented view functions in `journal/views.py` to handle the logic, and updated templates (`topics.html` and `topic.html`) with small delete forms. We learned that anything that changes data should use a POST request protected by `{% csrf_token %}`, and we used the `@require_POST` decorator to enforce it. By using redirect instead of render, we ensured seamless navigation after deletions without needing new pages. We also leveraged HTML entities to add intuitive icons, &#x2421; for deletion and &#x270D; for editing, giving the interface a polished, visual appeal. These additions make the app more dynamic and user-friendly while introducing key Django concepts like database relationships and template customization.

**Projected Lesson Read Time: Relative to the student.**

&#169; 2025 LogosTeach - All Rights Reserved.

[^1]: https://www.w3schools.com/html/html_entities.asp
