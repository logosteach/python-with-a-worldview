# Chapter 11: Building a Django Web App (Prayer Journal)

*Python with a Worldview*, Edition 1. Updated online lessons, November 2026.

> [!IMPORTANT]
> **Students: use these lessons instead of Chapter 11 in the printed textbook.** They fix errors in the printed chapter and were re-tested step by step with **Python 3.13**, **Django 5.2 LTS**, and **Bootstrap 5.3**. Lesson 6 follows PythonAnywhere's policies and help pages as of November 2026.

Start here: **[Chapter Introduction](000_chapter_introduction.md)**

| Lesson | Title | You will build |
| --- | --- | --- |
| 1 | [Getting Started](001_getting_started.md) | Project setup, models, admin site, home, topics, and topic pages |
| 2 | [Increasing Functionality](002_increasing_functionality.md) | Forms to add topics, add entries, and edit entries |
| 3 | [Deletions and HTML Entities](003_deletions_and_HTML_entities.md) | Safe (POST) delete buttons for topics and entries |
| 4 | [Creating User Accounts](004_creating_user_accounts.md) | Log in, log out, register, and private data for each user |
| 5 | [Styling with Bootstrap](005_styling_with_bootstrap.md) | Navbar, carousel, styled pages, static files for deployment |
| 6 | [Making Our Prayer Journal Live](006_making_our_app_live.md) | Your site online at `yourusername.pythonanywhere.com` |

## Folders

* `images/`: screenshots used inside the lessons.
* `project_images/`: the image files you download in Lesson 1, Step 13 and copy into your project's `static/resources/images/` folder (logo, favicons, and the three carousel slides).

## Biggest changes from the printed textbook

* One consistent version set (Python 3.13, Django 5.2 LTS, Bootstrap 5.3) and exact commands for Windows and macOS.
* Deleting and logging out use POST forms (logging out with a link stopped working in Django 5.0).
* Every page checks that the logged-in user owns the data, not just the topics list.
* The "Custom User Creation Form" section was removed. It crashes on Django 5.2 and is not needed.
* `STATIC_ROOT` is required, and `collectstatic` and `migrate` are run on PythonAnywhere.
* Lesson 6 has the correct WSGI settings (`prayer_journal.settings`), a secret `.env` file, and PythonAnywhere's current free-account rules (1-month web app expiry).
* Each lesson now has checkpoints and a **Common Mistakes** box.

&#169; 2025 LogosTeach - All Rights Reserved.
