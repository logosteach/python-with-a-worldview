---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-11-22
chapter_number: 11
lesson_number: 6
lesson_title: Making Our Prayer Journal Live
---

# Making Our Prayer Journal Live

> [!NOTE]
> **Note:** Make sure to try each of these code snippets below on your own. Don't just read. Do! You will learn more from typing the code and making mistakes along the way than you will from just reading.

> [!IMPORTANT]
> **Updated Lesson (November 2026).** This lesson was rewritten against PythonAnywhere's help pages as they stand in November 2026, with **Python 3.13** and **Django 5.2 LTS**. Several steps in the printed textbook no longer work (the virtual environment name, the `DJANGO_SETTINGS_MODULE` value, the Source code path, and the missing `migrate` and `collectstatic` steps). If the textbook and this page disagree, follow this page. Every PythonAnywhere fact below links to the help page it came from, so you can check it yourself if their site changes.

## Lesson Outline

- [Making Our Prayer Journal Live](#making-our-prayer-journal-live)
  - [Lesson Outline](#lesson-outline)
  - [Introduction](#introduction)
  - [What You Will Do In This Lesson](#what-you-will-do-in-this-lesson)
  - [PythonAnywhere.com](#pythonanywherecom)
    - [What a free account gets you (November 2026)](#what-a-free-account-gets-you-november-2026)
    - [Rigor and Precision](#rigor-and-precision)
  - [Part 1: On Your Own Computer](#part-1-on-your-own-computer)
    - [Step 1: Make a backup](#step-1-make-a-backup)
    - [Step 2: Get settings.py ready for the live site](#step-2-get-settingspy-ready-for-the-live-site)
    - [Step 3: Write down your requirements](#step-3-write-down-your-requirements)
    - [Step 4: Remove folders that should not be uploaded](#step-4-remove-folders-that-should-not-be-uploaded)
    - [Step 5: Compress the project](#step-5-compress-the-project)
  - [Part 2: On PythonAnywhere](#part-2-on-pythonanywhere)
    - [Step 6: Create a free account](#step-6-create-a-free-account)
    - [Step 7: Navigating your new account](#step-7-navigating-your-new-account)
    - [Step 8: Change the console prompt just for fun (optional)](#step-8-change-the-console-prompt-just-for-fun-optional)
    - [Step 9: Upload the compressed file](#step-9-upload-the-compressed-file)
    - [Step 10: Decompressing our project](#step-10-decompressing-our-project)
    - [Step 11: Create a new virtual environment](#step-11-create-a-new-virtual-environment)
    - [Step 12: Install Django and python-dotenv](#step-12-install-django-and-python-dotenv)
    - [Step 13: Create the secret .env file](#step-13-create-the-secret-env-file)
    - [Step 14: Prepare the database and static files](#step-14-prepare-the-database-and-static-files)
  - [Part 3: The Web Tab](#part-3-the-web-tab)
    - [Step 15: Add a new web app](#step-15-add-a-new-web-app)
    - [Step 16: Directing our virtual environment](#step-16-directing-our-virtual-environment)
    - [Step 17: The code category](#step-17-the-code-category)
    - [Step 18: Edit the WSGI file](#step-18-edit-the-wsgi-file)
    - [Step 19: Static files](#step-19-static-files)
    - [Step 20: Set up for HTTPS security](#step-20-set-up-for-https-security)
    - [Step 21: Reload the site](#step-21-reload-the-site)
  - [Keeping Your Free Site Running](#keeping-your-free-site-running)
  - [Updating Your Live Site Later](#updating-your-live-site-later)
  - [Error logs](#error-logs)
  - [Lesson Checkpoint](#lesson-checkpoint)
  - [Common Mistakes](#common-mistakes)
  - [What is a WSGI file anyway?](#what-is-a-wsgi-file-anyway)
  - [Beyond Python](#beyond-python)
    - [Learning Flask](#learning-flask)
  - [Challenge](#challenge)
  - [Summary](#summary)

## Introduction

Matthew 26:12 (NKJV) - "For in pouring this fragrant oil on My body, she did it for My burial."

Preparation is important. Sometimes, when preparing for something like a meal or a dinner visit from a relative or friend, there's room for error. At other times, preparation requires precision and care. In the Gospel of Matthew, a woman approaches Jesus and pours precious ointment on Him as an act of love. Those present, except for Jesus, respond with indignation and disgust. Yet Jesus explains that her action had a purpose. What the woman intended as a simple expression of gratitude served a greater role in God's plan, preparing the Lord Jesus for His burial. In an immense act of grace, Jesus declares that wherever the gospel is preached, her act of kindness will also be remembered and told.

In this lesson we are going to upload our web app to a live server online and then begin the process of _preparation._ This process will be highly detailed so pay close attention to the instructions.

> [!NOTE]
> **Note:** Typos are going to be the number #1 place where errors occur. You will be fine if you just commit to *taking each step one at a time and do not rush.* Check and double check your work and save your work as you progress.

> [!NOTE]
> **Note:** If something goes wrong, you will have to back track in the lesson to find out where the first error occurred. The [Error logs](#error-logs) section shows you how.

## What You Will Do In This Lesson

<pre class="console">
 YOUR COMPUTER (Part 1)              PYTHONANYWHERE (Parts 2 and 3)
 ----------------------              ------------------------------
 1. back up project_2                6.  make a free account
 2. edit settings.py                 9.  upload project_2.zip
 3. requirements.txt                 10. unzip it
 4. remove .venv, caches             11. make a new virtual environment
 5. zip project_2         ------->   12. install Django
                                     13. make a secret .env file
                                     14. migrate + collectstatic
                                     15-20. set up the Web tab
                                     21. Reload, and your site is LIVE!
</pre>

Your finished site will be at `https://yourusername.pythonanywhere.com`, where `yourusername` is the username you pick in Step 6.

> [!IMPORTANT]
> **About `yourusername`:** Everywhere in this lesson that you see `yourusername`, type **your own** PythonAnywhere username instead, exactly as it appears in your site's address (all lowercase). This is the single most common source of errors in this lesson.

## PythonAnywhere.com

Get ready to unleash your coding superpowers with PythonAnywhere, the ultimate playground for Python enthusiasts! This electrifying website lets you craft and perfect your own Python masterpieces with ease. But that's not all. Dive into the thrilling world of Django and build jaw-dropping web app projects right on the platform, or beam them up from your own machine like a tech wizard! With a turbo-charged built-in console, you'll command the Python shell and bash terminal like a pro. Unlock the secrets of bash commands and catapult your dazzling new web creations to the live web for the world to adore. PythonAnywhere isn't just a site. It's your launchpad to coding greatness!

### What a free account gets you (November 2026)

PythonAnywhere's free plan is called a **Beginner** account. Here is what it includes right now. Policies change, so check the linked pages if anything looks different.

| What | Free (Beginner) account | Source |
| --- | --- | --- |
| Web apps | **1** web app at `yourusername.pythonanywhere.com` | [Free Accounts Features](https://help.pythonanywhere.com/pages/FreeAccountsFeatures/) |
| Keeping it running | The web app **expires after 1 month** unless you log in and click **"Run until 1 month from today"** on the Web tab. (This was 3 months before January 2026.) | [Free Accounts Features](https://help.pythonanywhere.com/pages/FreeAccountsFeatures/), [PythonAnywhere blog](https://blog.pythonanywhere.com/221/) |
| Disk space | 512 MiB | [Free Accounts Features](https://help.pythonanywhere.com/pages/FreeAccountsFeatures/) |
| Consoles | 2 at a time, with 100 CPU-seconds per day | [Free Accounts Features](https://help.pythonanywhere.com/pages/FreeAccountsFeatures/) |
| Database | SQLite (what we use) works. MySQL and scheduled tasks are **not** included for accounts made after 2026-01-15. | [Free Accounts Features](https://help.pythonanywhere.com/pages/FreeAccountsFeatures/) |
| Internet from your code | Only to an approved list of sites (GitHub and PyPI are on it, so `git clone` and `pip install` work) | [Allowlist](https://www.pythonanywhere.com/whitelist/) |
| File uploads | Up to 100 MiB per file through the Files page | [Uploading and downloading files](https://help.pythonanywhere.com/pages/UploadingAndDownloadingFiles/) |
| Custom domain (like `myprayerjournal.com`) | **Paid accounts only** (paid plans start at $10/month) | [Pricing](https://www.pythonanywhere.com/pricing/) |
| HTTPS | Included automatically for `yourusername.pythonanywhere.com` | [HTTPS setup](https://help.pythonanywhere.com/pages/HTTPSSetup/) |

None of these limits are a problem for our prayer journal. You do **not** need a credit card or a paid plan for this lesson.

### Rigor and Precision

The setup process for our journal application is rigorous and demands precision. To ensure successful implementation, all settings must be accurately configured. Any oversight, such as an unset parameter or typographical error, will prevent the system from functioning correctly. I strongly recommend proceeding through the following steps methodically and remaining vigilant for potential mistakes. Additionally, I will guide you to the location of an error log file, which documents issues encountered during the process, enabling you to identify and resolve them efficiently.

## Part 1: On Your Own Computer

We are going to take the most direct route to get our project uploaded to PythonAnywhere. We are going to compress it into a zip file and then upload it. (If you already know how to use GitHub, there is a `git clone` option in Step 9.)

### Step 1: Make a backup

Before we do anything, we want to make a backup of all our hard work. If something goes horribly wrong, we will be grateful that we took this precaution.

**Windows users**

* Open the File Explorer on your computer and navigate to the location of your `project_2` root folder.
* Right click on the root folder and choose Copy.
* Right click again on any area that is not a folder or a file and choose Paste.
* Rename the new folder `project_2_backup`.
* You have now successfully created a back up of your project.

**macOS users**

* Open the Finder window on your computer and navigate to where your root project folder is located.
* Right click on the root project folder and select Duplicate.
* Give the duplicate folder the name `project_2_backup`.
* You have now successfully created a back up of your project.

> [!NOTE]
> **Note:** Now if something goes horribly wrong, we can return to `project_2_backup` and rename it `project_2` again. It will be like nothing happened.

Now that we have a backup, let's return to VS Code. Make sure that `project_2` is still the root project folder.

### Step 2: Get settings.py ready for the live site

On the live site we want `DEBUG` turned off, and we want a secret key that nobody else has seen. Here is why.

1. Security. When `DEBUG = True`, Django provides detailed error messages that show information you don't want your users to see, like pieces of your code and settings. If a user has a good understanding about how your site works, then they also can more easily hack it and cause problems for you. If for no other reason, this would be motivation enough to make sure `DEBUG = False` each time you deploy your site.
2. `DEBUG = True` also makes Django remember extra information about every request so it can show those detailed error pages. That is wasted work on a live site.
3. Static file serving. While in the development phase, Django serves your static files for you. On a live site this job belongs to the web server, which is much faster at it. With `DEBUG = False`, Django stops serving them, so we must set this up ourselves on PythonAnywhere (Step 19).

<mark>The **deployment phase** in website development is the stage where the completed or updated website (or its components) is transferred from a development or staging environment to the live production environment.</mark>

The `SECRET_KEY` is used to sign log in sessions and protect forms. The one in your `settings.py` was printed in plain text and is labeled `django-insecure-`. On the live site we will use a brand new key that lives in a hidden file on PythonAnywhere (Step 13), not in your code.

To make this work on **both** computers without editing the file back and forth, we will have `settings.py` read these two values from _environment variables_ when they exist, and use our development values when they do not. Open `project_2/prayer_journal/settings.py` and make these changes near the top.

```python
# project_2/prayer_journal/settings.py
import os  # NEW !
from pathlib import Path

# --- snip ---

# SECURITY WARNING: keep the secret key used in production secret!
# NEW UPDATE ! Keep your own django-insecure-... key inside the quotes.
SECRET_KEY = os.getenv('SECRET_KEY', 'django-insecure-...your old key stays here...')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.getenv('DJANGO_DEBUG', 'True') == 'True'  # NEW UPDATE !

ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'yourusername.pythonanywhere.com']  # NEW UPDATE !
```

* `os.getenv('SECRET_KEY', 'django-insecure-...')` means: _"Use the `SECRET_KEY` environment variable if it exists. If not, use this development key."_ On your computer there is no such variable, so nothing changes. On PythonAnywhere, the `.env` file from Step 13 provides the real one.
* `DEBUG` is `True` unless an environment variable named `DJANGO_DEBUG` says something other than `True`. On PythonAnywhere it will say `False`.
* `ALLOWED_HOSTS` is the list of web addresses your site is allowed to answer to. It protects against a trick called an HTTP Host header attack. If the address in the browser is not on this list, Django refuses with **"Bad Request (400)."** Replace `yourusername` with your PythonAnywhere username. If you have not made your account yet, pick your username now and use it in Step 6.

> [!WARNING]
> The textbook said to separate the parts of the host name in a special way and showed `your_user_name` with underscores. Both are wrong. A host name is just the web address without `https://` and without any `/`: `yourusername.pythonanywhere.com`. Underscores are not allowed in web addresses, and Django will answer `Bad Request (400)` if the name does not match exactly. See [PythonAnywhere: Django 400 Bad Request](https://help.pythonanywhere.com/pages/Django400BadRequest/).

:floppy_disk: Save the file. Run `python manage.py runserver` one more time and make sure the site still works on your computer. Then stop the server with `CTRL + C`.

### Step 3: Write down your requirements

A `requirements.txt` file lists every package your project needs, with exact version numbers, so the live server can install the same ones. With your virtual environment **active**, run:

<pre class="console">
(.venv) $ pip freeze > requirements.txt
</pre>

Open the new `requirements.txt` file in VS Code. It should look something like this (your version numbers may be newer):

```text
asgiref==3.13.0
Django==5.2.19
sqlparse==0.6.1
```

(On Windows you will also see a `tzdata` line. That is fine.)

### Step 4: Remove folders that should not be uploaded

Next, we are going to delete the `.venv` virtual environment folder, the Python cache folders, and VS Code's settings folder from `project_2`. A virtual environment only works on the computer that made it, so we will create a new one online. (Your backup from Step 1 still has everything.)

First, deactivate the virtual environment and make sure you are in the `project_2` folder.

**Windows (PowerShell)**

<pre class="console">
(.venv) PS> deactivate
PS> Remove-Item -Recurse -Force .venv
PS> Get-ChildItem -Recurse -Directory -Filter __pycache__ | Remove-Item -Recurse -Force
PS> Remove-Item -Recurse -Force .vscode, staticfiles -ErrorAction SilentlyContinue
</pre>

**macOS (Terminal)**

<pre class="console">
(.venv) $ deactivate
$ rm -rf .venv
$ find . -type d -name "__pycache__" -prune -exec rm -rf {} +
$ rm -rf .vscode staticfiles
</pre>

* The `__pycache__` command finds **every** `__pycache__` folder, however deep it is. (The textbook's `rm -R */__pycache__` missed the ones inside `migrations`.)
* It is fine if `.vscode` or `staticfiles` does not exist. We will create `staticfiles` fresh on the server.
* Do **not** delete `db.sqlite3`. It holds your accounts, topics, and entries, and we want them online too.

> [!NOTE]
> **"Permission denied" or "Access is denied"?** Close VS Code's terminal and any running server, then try again. On macOS, if it still fails, you can run the same command with `sudo` in front (for example `sudo rm -rf .venv`) and type your computer's log in password. `sudo` stands for **super user do**. Be very careful with `sudo rm`, and double check you are in the `project_2` folder first.

> [!TIP]
> **Want to keep working on your own computer later?** Re-create the virtual environment (Lesson 1, Steps 4-5), activate it, and run `pip install -r requirements.txt`.

### Step 5: Compress the project

Ok, go ahead now and zip/compress the `project_2` folder. This is the file we will upload to PythonAnywhere.

* **Windows:** In File Explorer, right-click the `project_2` folder and choose **Compress to ZIP file** (Windows 11) or **Send to > Compressed (zipped) folder** (Windows 10).
* **macOS:** In Finder, right-click the `project_2` folder and choose **Compress "project_2"**.

You should now have a file named `project_2.zip`. It should be small, usually just a few megabytes. If it is over 50 MB, the `.venv` folder is probably still inside. Go back to Step 4.

## Part 2: On PythonAnywhere

### Step 6: Create a free account

First, open a web browser and go to [https://www.pythonanywhere.com](https://www.pythonanywhere.com). Click on _Pricing & signup_ and then **Create a Beginner account** (the free one). Choose your username carefully. It becomes part of your site's address, `yourusername.pythonanywhere.com`, and it must match the `ALLOWED_HOSTS` line you wrote in Step 2. Confirm your email address, and then log in to your new account.

> [!NOTE]
> **Note:** You will be given an option to take a _tour_ of the site when you first login. While you are not required to take this tour, it is **HIGHLY** recommended.

![pythonanywhere dashboard](images/pythonanywhere_dashboard.png)

_This is what the PythonAnywhere dashboard looked like after logging in with a new account. Their design may look a little different today._

### Step 7: Navigating your new account

Across the top of every page are the main menu items: **Dashboard**, **Consoles**, **Files**, **Web**, and **Tasks**. In your PythonAnywhere dashboard you will see a section named _Files_. Click on the <mark>Browse files</mark> button located in this section. You will then navigate to a page where your account folders are on the left and the files are on the right.

![PythonAnywhere Browse Files Page](images/pythonanywhere_browse_files.png)

_This is what the "Browse Files" page should look like._

In the folders section, make a note of the `.virtualenvs` folder. This is where PythonAnywhere keeps the virtual environments you create. We will come back to it.

Next, click on the Dashboard menu item at the top of the page to return to the Dashboard. Find the **New console:** section and click on the `$ Bash` button to open a new bash shell. The new bash shell (terminal session) will take a moment to load.

If you click on the session name in the upper left hand corner, you can rename your session to something more individualized. I am changing mine to `project2admin`, just like my username. This will make things simpler down the road. Click on the checkmark when you have something you like.

![pythonanywhere rename console session](images/pythonanywhere_name_session.png)

> [!NOTE]
> **Note:** If you need to get out of the terminal session on the PythonAnywhere site and back to the dashboard there is a hamburger icon in the upper right hand side of the screen (three horizontal lines). Click on this and choose Dashboard.
>
> ![hamburger icon](images/pythonanywhere_hamburger_icon.png) _This is what the icon should look like._

> [!NOTE]
> **Free accounts can have 2 consoles open at once.** If PythonAnywhere will not let you open a new one, go to the **Consoles** tab and close an old one. Each console also keeps running after you close the browser tab, so you can come back to it later from the **Consoles** tab.

### Step 8: Change the console prompt just for fun (optional)

Next, let's change the prompt in our console. The default prompt shows the time and the folder, something like `23:31 ~ $`. Let's change this by editing a hidden file in your home folder named `.bashrc`. We will do this with the built-in `nano` command. `nano` is a terminal text editor that has been part of the unix/linux world for a very very long time now. Type the following command into your terminal window: `nano ~/.bashrc`.

> [!NOTE]
> The `.bashrc` file in a Linux system is a shell script that runs whenever a new interactive, non-login Bash shell is started. Its main purpose is to customize the Bash shell environment for the user.

The `~` symbol is a shortcut to your home folder (`/home/yourusername`). This is where the `.bashrc` file is hidden. Use the arrow keys to go to the **very bottom** of the file and add this new line:

```bash
PS1="yourusername $ "
```

`PS1` is a system variable that controls your terminal prompt text. Adding the line at the bottom overrides the old value without deleting it, which is good practice so you do not lose the old prompt.

Now type `CTRL + X`.

You will be prompted at the bottom of the screen to `Save modified buffer?`. Type `Y` and hit Enter.

Now it is time to `source` our `.bashrc` file again so that it runs.

Type in the following command: `source ~/.bashrc` and hit enter. You should now see a whole new prompt in your bash terminal. Here is what mine looks like.

![pythonanywhere my new console prompt](images/pythonanywhere_new_prompt.png)

_For more information on how to customize a linux terminal prompt [Click Here!](https://www.howtogeek.com/307701/how-to-customize-and-colorize-your-bash-prompt/)_

> [!NOTE]
> **Note:** You can change the font size by typing CTRL with the + key on the keyboard on Windows, or Command and the + key for macOS.

### Step 9: Upload the compressed file

Next, in the Dashboard section, click on "Browse files" (or click the **Files** menu item). Make sure you are in your home folder, `/home/yourusername`. Click the <mark>Upload a file</mark> button and navigate to the folder where your compressed `project_2.zip` file is located. Choose `OK`/`Open` and then... <mark>**WAIT**, **and WAIT**, **and WAIT**.</mark>

You may, or may not see a little progress bar at the top of the page. If you do not, then don't worry about it. I discovered that I should not put too much confidence in that little bar.

![Upload Progress Bar](images/pythonanywhere_upload_progress.png)

_This blue bar icon may or may not appear. Do not worry if it does not appear for you._

It may take some time for this to have the effect you want. Mine did. `project_2.zip` will eventually appear in the Files section in your PythonAnywhere page. When it does, proceed to the next step.

> [!NOTE]
> **Note:** Some users will have to wait longer and try to refresh the page after a few minutes. Each uploaded file can be up to 100 MiB ([PythonAnywhere: Uploading and downloading files](https://help.pythonanywhere.com/pages/UploadingAndDownloadingFiles/)). Our zip file is far smaller than that.

> [!TIP]
> **Already using GitHub?** PythonAnywhere's own recommendation is to `git clone` your project from a Bash console instead of uploading a zip ([Deploying an existing Django project](https://help.pythonanywhere.com/pages/DeployExistingDjangoProject/)). Free accounts can reach GitHub ([Using GitHub and other version control](https://help.pythonanywhere.com/pages/ExternalVCS/)). If you do this, **do not** put `db.sqlite3` or `.env` on GitHub. Your database will then start empty, so after Step 14 also run `python manage.py createsuperuser`. For a private repository you will need a GitHub personal access token instead of your password. Then skip Step 10.

### Step 10: Decompressing our project

Now, return to your console session. (From the Dashboard, look under **Consoles** for the one you opened. If it is gone, open a new `$ Bash` console.) Type `ls` and you should see your `project_2.zip` file there. Simply type in the command: `unzip project_2.zip` and then hit Enter/Return. **WAIT**. A lot of text will appear on the screen as the project decompresses. Once this is done type: `CTRL + L` to clear the terminal window and then type `ls` to view the contents of your folder. You should now see a `README.txt` file, a `project_2.zip` file, and a `project_2` folder.

> [!NOTE]
> **Note:** Mac users will also see a `__MACOSX` folder. You can delete this with the command: `rm -r __MACOSX`. Additionally for Mac users, if you see any `.DS_Store` files in your site anywhere, go ahead and just delete them (`find ~/project_2 -name .DS_Store -delete`). These are made on the Mac operating system for Finder's own purposes and only take up space on our site. They are virtually use-less here.

Next, remove the old zip file with the command: `rm project_2.zip`. Then check that `manage.py` is where we expect it:

<pre class="console">
yourusername $ ls ~/project_2
accounts  db.sqlite3  journal  manage.py  prayer_journal  requirements.txt  spec.md  static
</pre>

> [!WARNING]
> If you see another `project_2` folder inside `~/project_2` (so `manage.py` is at `~/project_2/project_2/manage.py`), your zip tool added an extra folder. Fix it with `mv ~/project_2 ~/project_2_tmp && mv ~/project_2_tmp/project_2 ~/project_2 && rm -r ~/project_2_tmp`, then check again.

Ok, we are now one-third of the way there. &#128515;

### Step 11: Create a new virtual environment

Next up, we must create a new virtual environment on the PythonAnywhere site. PythonAnywhere has a special command for making virtual environments. It is the `mkvirtualenv` command. It creates the environment inside the `.virtualenvs` folder **and** activates it for you.

We will name our environment `prayer_venv`. (The textbook used `.venv`, but a name that starts with a dot is hidden, easy to mistype, and confusing on the Web tab. A clear name is better.) The `--python` part picks the Python version. Use **Python 3.13**, the same version we used on our own computer.

<pre class="console">
yourusername $ mkvirtualenv --python=/usr/bin/python3.13 prayer_venv
...
(prayer_venv) yourusername $
</pre>

Your virtual session is now activated. There should be a `(prayer_venv)` prompt next to your original prompt just like when you were in VS Code.

> [!NOTE]
> **Note:** If you need to deactivate the virtual environment then just type `deactivate` at any time. To turn it back on later, in any new console, type `workon prayer_venv`. Remember this command. You will need it every time you open a new console.

> [!NOTE]
> **Which Python versions are available?** That depends on your account's _system image_. New accounts can use Python 3.13 right now. If `/usr/bin/python3.13` is "not found," use the newest version your account has (3.10 or newer works with Django 5.2), and pick **that same version** in Step 15. See [PythonAnywhere: Python versions](https://help.pythonanywhere.com/pages/PythonVersions/).

### Step 12: Install Django and python-dotenv

With `(prayer_venv)` showing in your prompt, install the packages from your `requirements.txt` file, plus one more package, `python-dotenv`, that the live site needs to read the secret `.env` file we make next.

<pre class="console">
(prayer_venv) yourusername $ cd ~/project_2
(prayer_venv) yourusername $ pip install -r requirements.txt
(prayer_venv) yourusername $ pip install python-dotenv
(prayer_venv) yourusername $ python -m django --version
5.2.19
</pre>

Give it some time. PythonAnywhere notes that Django can take a while to install because it creates a lot of small files. Your version number may be a newer `5.2.x`. That is fine. If you did not make a `requirements.txt`, use `pip install "django==5.2.*"` instead.

### Step 13: Create the secret .env file

Now we create the hidden `.env` file that holds our live site's private settings. First, make a brand new secret key:

<pre class="console">
(prayer_venv) yourusername $ python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
<mark>a-long-random-string-of-50-characters-appears-here</mark>
</pre>

Highlight the long random string with your mouse and copy it (`CTRL + C` on Windows usually works in the PythonAnywhere console, or right-click and choose Copy). Now open a new file with `nano`:

<pre class="console">
(prayer_venv) yourusername $ nano ~/project_2/.env
</pre>

Type these two lines, pasting your own key between the single quotes:

```bash
export SECRET_KEY='paste-your-long-random-key-here'
export DJANGO_DEBUG=False
```

Press `CTRL + X`, then `Y`, then Enter to save.

* Use **single quotes** around the key. Secret keys contain symbols like `$` and `#` that would cause trouble without them.
* `DJANGO_DEBUG=False` turns debugging off on the live site.
* **Never share this file, and never upload it to GitHub.** This is how PythonAnywhere recommends keeping secrets out of your code: [Setting environment variables for web apps](https://help.pythonanywhere.com/pages/EnvironmentVariables/).

### Step 14: Prepare the database and static files

Still inside `~/project_2` with `(prayer_venv)` active, run these commands.

<pre class="console">
(prayer_venv) yourusername $ python manage.py migrate
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, journal, sessions
Running migrations:
  No migrations to apply.
(prayer_venv) yourusername $ python manage.py collectstatic

<mark>182</mark> static files copied to '/home/yourusername/project_2/staticfiles'.
</pre>

* `migrate` makes sure the database matches our models. Because we uploaded our `db.sqlite3`, it should say "No migrations to apply." (If you used `git clone`, it will create all the tables, and you should now run `python manage.py createsuperuser`.)
* `collectstatic` copies **all** static files (ours, Bootstrap's, and the admin site's) into the `staticfiles` folder, because we set `STATIC_ROOT` in Lesson 5. In Step 19 we will tell PythonAnywhere to serve that folder.

> [!TIP]
> **Checkpoint:** Type `python manage.py check`. It should say `System check identified no issues (0 silenced).` If it shows an error, fix it now. It will be much harder to find once we move to the Web tab.

## Part 3: The Web Tab

### Step 15: Add a new web app

Now go to the Dashboard and select the **Web** menu item. Choose the <mark>Add a new web app</mark> button. A wizard dialog box should appear. It tells you your site's address will be `yourusername.pythonanywhere.com`. Click on <mark>Next</mark>.

Then, choose <mark>Manual configuration</mark>, then <mark>Python 3.13</mark> (the same version you used in Step 11).

> [!WARNING]
> Choose **Manual configuration**, **not** the "Django" option. PythonAnywhere's own guide says the Django option is "for new projects only." It would create a brand new, empty Django project instead of using ours. ([Deploying an existing Django project](https://help.pythonanywhere.com/pages/DeployExistingDjangoProject/))

After you click Python 3.13 you will see a manual configuration message that looks something like this.

![manual configuration instructions](images/pythonanywhere_manual_config.png)

We will explain what a WSGI file is shortly. <mark>Click on the Next button.</mark> Then wait while the site prepares your configuration page.

A config page should now appear for your new web app. Here are the various categories you can edit on this page.

* *Reload* (reloads the site once all settings are ready)
* *Best before date* (the **"Run until 1 month from today"** button for free accounts. See [Keeping Your Free Site Running](#keeping-your-free-site-running).)
* *Traffic* (keep track of the traffic your site is getting)
* *Code* (These are the files your site is running. We will set these shortly)
* *Virtualenv* (the virtual environment you are using)
* *Log files* (These are critical logs created when your site is running. Of particular importance is the Error log file. You will need to know where this file is and how to read it if something goes wrong during set up, and unless we have done everything perfectly here, something WILL go wrong. :smiley:)
* *Static files* (where your static files are located)
* *Security* (HTTPS settings so that people can access your site securely)
* *Disable* (Turn the site off)
* *Delete* (Delete your web app)

### Step 16: Directing our virtual environment

Go to the <mark>Virtualenv</mark> category and click the red text: <mark>Enter path to a virtualenv, if desired</mark>.

Type the short name of your virtual environment:

```text
prayer_venv
```

Then select the checkmark icon :white_check_mark:. PythonAnywhere fills in the full path for you, `/home/yourusername/.virtualenvs/prayer_venv`. Hopefully, fingers crossed, it will accept the path. If it doesn't, something got named wrong somewhere, and yes, you must backtrack through this lesson to find out what it is. :frowning: (Type `lsvirtualenv` in your console to see the exact names of your virtual environments.)

### Step 17: The code category

Next, go to the <mark>Code category</mark>. You will see four items there.

* Source code
* Working directory
* WSGI configuration file
* Python version

Your Python version should be Python 3.13 (or the version you chose). The WSGI configuration file should be `/var/www/yourusername_pythonanywhere_com_wsgi.py`. (Yes, this file name uses underscores. It is a file name, not a web address.)

Set **Source code** to the folder that contains `manage.py`:

```text
/home/yourusername/project_2
```

and select the check mark :white_check_mark:. Set **Working directory** to the same path. These two are mostly for your convenience (they give you handy links), but setting them correctly avoids confusion later. (The textbook's `/home/yourUserName/project_2/prayer_journal` was one folder too deep.)

### Step 18: Edit the WSGI file

Click on the `/var/www/yourusername_pythonanywhere_com_wsgi.py` link and your page will open up to an online text-editor. **This** is the WSGI file PythonAnywhere uses. It ignores the `wsgi.py` file inside your `prayer_journal` folder. Erase all the content that is currently there and replace it with the text given here. <mark>Any place you see `yourusername` replace it with your actual username.</mark>

```python
# /var/www/yourusername_pythonanywhere_com_wsgi.py
# This file contains the WSGI configuration required to serve up your
# web application at https://yourusername.pythonanywhere.com/
# It works by setting the variable 'application' to a WSGI handler.
import os
import sys

# The folder that contains manage.py
path = '/home/yourusername/project_2'
if path not in sys.path:
    sys.path.insert(0, path)

# Load SECRET_KEY and DJANGO_DEBUG from our secret .env file (Step 13)
from dotenv import load_dotenv
load_dotenv(os.path.join(path, '.env'))

# Tell Django where settings.py is: the prayer_journal folder, settings.py file
os.environ['DJANGO_SETTINGS_MODULE'] = 'prayer_journal.settings'

# Serve Django via WSGI
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

The two values you must get exactly right are:

| Line | Value | Why |
| --- | --- | --- |
| `path` | `/home/yourusername/project_2` | The folder that contains `manage.py`. |
| `DJANGO_SETTINGS_MODULE` | `prayer_journal.settings` | The folder that contains `settings.py`, a period, then `settings` (no `.py`). |

> [!WARNING]
> The textbook used `'project_2.prayer_journal.settings'`. That only works by accident, when your home folder happens to be on Python's search path. Otherwise the site fails with `ModuleNotFoundError: No module named 'project_2'`. Because `path` already points **into** `project_2`, the settings module starts at `prayer_journal`. This matches PythonAnywhere's own example, where `path = '/home/myusername/mysite'` goes with `'mysite.settings'`.

Save :floppy_disk: the file using the green `Save` button at the top of the page and then navigate back to the Web tab.

### Step 19: Static files

In the previous lesson we set `STATIC_ROOT`, and in Step 14 `collectstatic` copied all our static files into one folder: `staticfiles/`. This is where we now direct our web app to find those files. Find the <mark>Static files category</mark> on the Web tab. Click **Enter URL** and **Enter path** to fill in one row:

| URL | Directory |
| --- | --- |
| `/static/` | `/home/yourusername/project_2/staticfiles` |

Select the check mark after each one.

* The URL must match `STATIC_URL` in `settings.py`, with a slash on both sides: `/static/`.
* The directory must match `STATIC_ROOT`, the `staticfiles` folder, **not** the `static` folder.

See [PythonAnywhere: Django static files](https://help.pythonanywhere.com/pages/DjangoStaticFiles/).

### Step 20: Set up for HTTPS security

Your `yourusername.pythonanywhere.com` site already has an HTTPS certificate, for free, with nothing to set up ([HTTPS setup](https://help.pythonanywhere.com/pages/HTTPSSetup/)). In the <mark>Security category</mark>, switch **Force HTTPS** to **Enabled**. Now anyone who types `http://` is automatically sent to the secure `https://` address ([Forcing HTTPS](https://help.pythonanywhere.com/pages/ForcingHTTPS/)).

### Step 21: Reload the site

Wow! That was a lot of configuration work! Scroll to the top of the Web tab and select the green <mark>Reload yourusername.pythonanywhere.com</mark> button. Wait until the spinning stops and then open a new tab and type in the following URL: `https://yourusername.pythonanywhere.com` and hit Enter/Return.

If, and I mean **IF** everything was done correctly, you now should have your site online and ready to go! :tada: **Congratulations!** :tada:

> [!IMPORTANT]
> **Every time you change any file on PythonAnywhere** (a `.py` file, a template, the `.env` file, or the WSGI file), you must click **Reload** on the Web tab before you will see the change. ([Reloading your web app](https://help.pythonanywhere.com/pages/ReloadWebApp/))

## Keeping Your Free Site Running

Free web apps on PythonAnywhere have a **1 month expiry** ([Free Accounts Features](https://help.pythonanywhere.com/pages/FreeAccountsFeatures/)). To keep your prayer journal online:

1. Log in to PythonAnywhere at least once a month.
2. Go to the **Web** tab.
3. Click the **"Run until 1 month from today"** button.

If you miss the date, your site is switched off until you log in and extend it again. Your files stay in your account. Log in, click the button, and click **Reload** to turn it back on. (Unused web apps expire after 1 month for free accounts as of January 2026. See the [PythonAnywhere blog post](https://blog.pythonanywhere.com/221/).)

> [!NOTE]
> Since January 2026, free accounts get help through PythonAnywhere's [forums](https://www.pythonanywhere.com/forums/) and [help pages](https://help.pythonanywhere.com/) instead of direct email support. Ask your teacher first!

## Updating Your Live Site Later

Want to change something after your site is live? Do **not** upload a whole new `project_2.zip` and unzip it over the old one. That would replace your live `db.sqlite3` with the copy from your computer and erase any accounts and prayers added online. Instead:

1. Change and test the file on your own computer.
2. On PythonAnywhere, go to **Files**, open the matching folder, and use **Upload a file** to replace just that file (or edit it directly in PythonAnywhere's editor).
3. If you changed `models.py`, upload the new migration file too, then in a console run `workon prayer_venv`, `cd ~/project_2`, and `python manage.py migrate`.
4. If you changed anything in `static/`, run `python manage.py collectstatic` in the console.
5. Click **Reload** on the Web tab.

## Error logs

What if something goes wrong? Return to the Web tab and scroll down to the _Log files_ section. There is an error log with the name `yourusername.pythonanywhere.com.error.log`. To show you how this works, I am going to create an error on purpose, reload the site, and then view this error log so you can see with me what the output looks like. Then we will read the output and troubleshoot how to fix the problem.

I have gone into my `/var/www/project2admin_pythonanywhere_com_wsgi.py` file and broken the line that sets `os.environ['DJANGO_SETTINGS_MODULE']`. Next, I refresh my site using the Reload button found at the top of the Web tab. Next, I try to visit my site in a web-browser at: `https://project2admin.pythonanywhere.com` and I get the following page displayed.

![something went wrong](images/pythonanywhere_something_went_wrong.png)

Next, I navigate back to the Web tab, scroll down to the Log files category and right click the error log link to open it in a new tab. (The terminal command `tail -n 40 /var/log/yourusername.pythonanywhere.com.error.log` will show the newest 40 lines of the same log.) It then opens a page with the following error log.

![my error log](images/pythonanywhere_error_log.png)

_This screenshot was taken with the textbook's older WSGI file, so the settings path shown in it is `project_2.prayer_journal.settings`. Yours should say `prayer_journal.settings` (Step 18)._

So, what was the error that I introduced? If you look carefully where it says **KeyError** the problem is when I am assigning my `os.environ[]` element. I used a `==` instead of a `=`. An easy mistake to make. &#128518;

I will now re-open the WSGI file and fix this error. Save my edit. Reload the site with the Reload button and this will fix my problem. The site loads again! &#127881;

> [!NOTE]
> **Note:** The error log can get large quickly. Each time an error is generated, the server appends the new error log information to the old one. **The newest errors are at the bottom of the log file**, while the older errors are located near the top. When a file gets too large, PythonAnywhere starts a new error log file and saves the old one with a number at the end.
>
> You can find your log files in the folder: `/var/log`. Next to the error log is the **server log**, which also shows problems that happen while your site is starting up.

For more help reading errors, see [PythonAnywhere: Debugging import errors](https://help.pythonanywhere.com/pages/DebuggingImportError/) and [Debugging static files](https://help.pythonanywhere.com/pages/DebuggingStaticFiles/).

## Lesson Checkpoint

Your live site is finished when **all** of these work at `https://yourusername.pythonanywhere.com`:

- [ ] The home page loads **with** Bootstrap styling and the carousel pictures.
- [ ] Typing `http://` (no "s") switches to `https://` with a padlock.
- [ ] You can log in with the superuser account from your computer, and your topics are there.
- [ ] You can register a brand new account, add a topic and an entry, edit the entry, and delete it.
- [ ] Logging out works.
- [ ] While logged in, `https://yourusername.pythonanywhere.com/topics/99999/` shows a plain "Not Found" page (**not** a yellow Django debug page). That proves `DEBUG` is off.
- [ ] `https://yourusername.pythonanywhere.com/admin/` shows the styled admin log in page.
- [ ] You know where the **"Run until 1 month from today"** button is.

## Common Mistakes

> [!WARNING]
> **Common Mistakes (and how to fix them)**
>
> * **"Bad Request (400)".** The address is missing from `ALLOWED_HOSTS`, or it is misspelled. It must be exactly `'yourusername.pythonanywhere.com'` (your username, all lowercase, no `https://`, no `/`). Fix `settings.py` on PythonAnywhere (Files tab), then **Reload**. ([Django 400 Bad Request](https://help.pythonanywhere.com/pages/Django400BadRequest/))
> * **"Something went wrong :-(" page.** Open the **error log** and read the **bottom** lines. The last line of the error usually names the problem.
> * **`ModuleNotFoundError: No module named 'django'`.** The Virtualenv on the Web tab is empty or wrong, or Django was installed while the virtual environment was **not** active. Check the Virtualenv path (Step 16), then `workon prayer_venv` and `pip install -r requirements.txt`.
> * **`ModuleNotFoundError: No module named 'prayer_journal'` (or `'project_2'`).** The `path` or `DJANGO_SETTINGS_MODULE` line in the WSGI file is wrong (Step 18). Check spelling and capital letters.
> * **`ModuleNotFoundError: No module named 'dotenv'`.** You skipped `pip install python-dotenv` (Step 12), or installed it outside the virtual environment.
> * **The site works but has no styling (plain text, no carousel).** The Static files mapping is wrong or missing, or you did not run `collectstatic`. The directory must end in `staticfiles`, not `static`. Reload after fixing. ([Debugging static files](https://help.pythonanywhere.com/pages/DebuggingStaticFiles/))
> * **`no such table: journal_topic` or `no such table: auth_user`.** The database is missing or empty. Run `python manage.py migrate` in `~/project_2`, and if you used `git clone`, also `createsuperuser`.
> * **You see the yellow Django debug page online.** `DEBUG` is still on. Check that `.env` contains `export DJANGO_DEBUG=False` (capital F), that the WSGI file loads it, and Reload.
> * **"You changed a file but the site did not change."** You forgot to click **Reload**.
> * **`mkvirtualenv: command not found` or `python3.13: not found`.** Check the spelling. If 3.13 is not available on your account, use the newest version it has in **both** Step 11 and Step 15 ([Python versions](https://help.pythonanywhere.com/pages/PythonVersions/)).
> * **Upload never finishes.** Make sure `.venv` is not inside your zip (Step 4). Refresh the Files page after a few minutes.
> * **Your site stopped working after a few weeks.** The free web app expired. Click **"Run until 1 month from today"** on the Web tab and Reload.

## What is a WSGI file anyway?

WSGI stands for Web Server Gateway Interface. It acts as a bridge between our app and the online server at PythonAnywhere.com. WSGI is a standard. This means that it is _well defined_ by an online community and documented. The documentation can be found in the PEP 333 doc and updated in the PEP 3333 doc. WSGI itself is not really a file per-se, but a protocol. A set of rules ensuring compatibility between Python apps and web servers. Our WSGI _file_ is simply the small Python file that follows those rules for our site. Its purpose is composed of several layers.

* Defines the `application` object that the web server calls for every request.
* Connects the App to the Web Server.
* Sets up the environment (our `path`, our `.env` file, and our settings module).
* Enables scalability and deployment.

In short, without WSGI each new site/web app would need a custom interface to interact with each kind of server. This establishes a universal standard so we do not have to waste our time with infinite and varied customization files.

**"Ash nazg durbatulûk, ash nazg gimbatul!"**

_"One ring to rule them all, one ring to find them!" Or in our case, one file to rule them all, one file to bind them! Sorry. I couldn't resist a LOTR reference here. &#128513;_

> [!NOTE]
> **Note:** A PEP (Python Enhancement Proposal) is a design document that proposes new features, improvements, or changes to the Python programming language. It serves as the primary mechanism for suggesting and discussing modifications to Python's core functionality, standard library, or development process. You can read [PEP 3333](https://peps.python.org/pep-3333/) online.

## Beyond Python

The Lord prepares us for every good work in Jesus Christ. (Ephesians 2:10) The amount of work that He does behind the scenes we won't even begin to comprehend until we are with and reigning with Him in His presence. It's nice when things are simplified for us.

Other hosting platforms try to simplify deployment even further. With Heroku, for example, you push your Django app live using `git` commands and can add tools like PostgreSQL for databases. Heroku no longer has a free plan, so it is something to explore when you are ready to pay for hosting. Explore it to see how easy deployment can be, sharing your prayer journal with the world.

**Learn More**: [Heroku: Getting Started on Heroku with Python](https://devcenter.heroku.com/articles/getting-started-with-python)

### Learning Flask

Some of you out there just don't know when to quit! You just want more. Ok, fine then. Here is a book recommendation for you. Search online for:

> Flask Web Development: Developing Web Applications with Python
>
> 2nd Edition by Miguel Grinberg
>
> O'Reilly Media, April 24, 2018
>
> ISBN-10: 1491991739, ISBN-13: 978-1491991732

## Challenge

**Challenge 1: A Friendly "Not Found" Page**

With `DEBUG = False`, visitors who type a wrong address see a plain "Not Found" page. Make your own friendly 404 page that matches the rest of your site, shining like a light to others (Matthew 5:16).

**Steps to Guide You**:
1. On your computer, create `journal/templates/404.html` (directly in `templates`, not in `templates/journal`).
2. Have it `{% extends 'journal/base.html' %}` and show a kind message with a link back to the home page.
3. Upload just that one file to the same folder on PythonAnywhere (see [Updating Your Live Site Later](#updating-your-live-site-later)), then Reload.
4. Log in, then visit `https://yourusername.pythonanywhere.com/topics/99999/` to see it. (Logged out, you are sent to the log in page first.)

**Online Search Text**: "Django custom 404 template" or "Django handler404"

> [!NOTE]
> The textbook's challenge to make a subdomain like `prayer.yourusername.pythonanywhere.com` is not possible on PythonAnywhere. A free account gets only `yourusername.pythonanywhere.com`, and other domain names require a paid account ([Pricing](https://www.pythonanywhere.com/pricing/)).

**Challenge 2: Add a Database Migration**

Introduce a new feature, like an `answered` field in the `Entry` model, and deploy it live. Run migrations on PythonAnywhere to update the database, reflecting the care we take to record God's answers in our prayers.

**Steps to Guide You**:
1. Locally, add `answered = models.BooleanField(default=False)` to `Entry` in `journal/models.py`, and add `'answered'` to `EntryForm`'s `fields` list.
2. Run `python manage.py makemigrations` and `python manage.py migrate` locally and test.
3. Upload **only** the changed files (`models.py`, `forms.py`, and the new file in `journal/migrations/`) to the matching folders on PythonAnywhere. Do **not** upload your local `db.sqlite3`.
4. In a console, `workon prayer_venv`, `cd ~/project_2`, then run `python manage.py migrate`, and Reload.
5. Test by editing an entry online to mark it answered.

**Online Search Text**: "Django migrations PythonAnywhere" or "Django model field boolean"

> [!NOTE]
> **Note:** Back up your database before migrating: `cp ~/project_2/db.sqlite3 ~/db_backup.sqlite3`. Errors can disrupt data. Precision is key!

**Challenge 3: Explore Flask**

Take a leap beyond Django by building a simple Flask app, inspired by the Beyond Python suggestion. Create a basic "Hello, World" page, mirroring the boldness of sharing faith globally.

**Steps to Guide You**:
1. On your computer, make a new folder and virtual environment, then `pip install flask`.
2. Create `app.py`:
   ```python
   from flask import Flask

   app = Flask(__name__)


   @app.route('/')
   def hello():
       return 'Hello, World!'
   ```
3. Run it with `flask --app app run` and visit `localhost:5000`.
4. Read how Flask is deployed on PythonAnywhere: [Flask on PythonAnywhere](https://help.pythonanywhere.com/pages/Flask/).

> [!NOTE]
> **Note:** A free PythonAnywhere account has only **one** web app, and your prayer journal is using it. Keep your Flask app on your own computer unless your teacher tells you otherwise.

**Online Search Text**: "Flask quickstart" or "Flask PythonAnywhere deployment"

## Summary

In this final lesson, we brought our prayer journal app to life on PythonAnywhere, mirroring the purposeful preparation of the woman in Matthew 26:12. On our own computer we made a backup, moved `SECRET_KEY` and `DEBUG` into environment variables, set `ALLOWED_HOSTS`, wrote a `requirements.txt` file, and zipped a clean copy of the project. On PythonAnywhere we uploaded and unzipped it, created a Python 3.13 virtual environment with `mkvirtualenv`, installed Django 5.2 LTS and `python-dotenv`, created a secret `.env` file, and ran `migrate` and `collectstatic`. On the Web tab we chose Manual configuration, connected our virtual environment, pointed the WSGI file at `prayer_journal.settings`, mapped `/static/` to `staticfiles`, forced HTTPS, and reloaded. We learned to read the error log to troubleshoot, how to update the live site safely, and how to keep a free site running each month, making our app a global testimony of faith and functionality.

**Projected Lesson Read Time: I have no idea what-so-ever.** :smiley:

&#169; 2025 LogosTeach - All Rights Reserved.
