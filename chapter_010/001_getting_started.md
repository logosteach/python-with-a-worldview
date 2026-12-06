---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-12-06
chapter_number: 10
lesson_number: 1
lesson_title: Making a Video Game - Getting Started
---

# Making a Video Game - Getting Started!

> [!NOTE]
> **Note:** Make sure to try each of these code snippets below on your own. Don't just read. Do! You will learn more from typing the code and making mistakes along the way than you will from just reading.

> [!IMPORTANT]
> **Updated Lesson (December 2026).** This online version of the lesson replaces the printed textbook version. Every step was re-tested with **Python 3.13** and **pygame-ce 2.5** (2.5.8), the Community Edition of Pygame. If the textbook and this page disagree, follow this page.

## Lesson Outline

- [Making a Video Game - Getting Started!](#making-a-video-game---getting-started)
  - [Lesson Outline](#lesson-outline)
  - [Introduction](#introduction)
  - [Do not rush](#do-not-rush)
  - [Become a researcher](#become-a-researcher)
  - [Avoid copy and paste if you can](#avoid-copy-and-paste-if-you-can)
  - [By the end of this lesson](#by-the-end-of-this-lesson)
  - [Learning to read the documentation](#learning-to-read-the-documentation)
  - [Installing pip and pygame-ce](#installing-pip-and-pygame-ce)
  - [Scaffolding the game](#scaffolding-the-game)
  - [Editing the code](#editing-the-code)
  - [Begin step by step](#begin-step-by-step)
    - [Step 1: Create the root project folder](#step-1-create-the-root-project-folder)
    - [Step 2: Create a virtual environment and install pygame-ce](#step-2-create-a-virtual-environment-and-install-pygame-ce)
    - [Step 3: The images folder and main.py](#step-3-the-images-folder-and-mainpy)
    - [The spritesheets we will use](#the-spritesheets-we-will-use)
    - [Step 4: The game scaffold](#step-4-the-game-scaffold)
    - [Explanation of the scaffold](#explanation-of-the-scaffold)
  - [The settings class](#the-settings-class)
    - [Step 5: settings.py](#step-5-settingspy)
  - [Scaling the screen up](#scaling-the-screen-up)
  - [Time for our hero](#time-for-our-hero)
    - [Step 6: gator.py](#step-6-gatorpy)
  - [Gator class explanation](#gator-class-explanation)
  - [Creating and drawing our gator](#creating-and-drawing-our-gator)
  - [Lesson Checkpoint](#lesson-checkpoint)
  - [Common Mistakes](#common-mistakes)
  - [Beyond Python](#beyond-python)
    - [The screen coordinate system](#the-screen-coordinate-system)
    - [Drawing to a screen](#drawing-to-a-screen)
  - [Challenge](#challenge)
  - [Summary](#summary)

## Introduction

Luke 14:28 (NKJV) - "For which of you, intending to build a tower, does not sit down first and count the cost, whether he has enough to finish it?"

What is the cost you will have to pay to accomplish this project? Time, patience, stick-to-it-ive-ness (also known as perseverance), and honing your trouble-shooting skills when (not if) you encounter errors. These are the primary costs that will need to be paid to complete this project successfully.

In this lesson we are going to begin building a video game! The name of the game is _Gator Invader_! The evil gator king has set his armies against you! Why? Because you possess the ancient ability to breathe fire, a trait that only belongs to the royal gator family, hence, the king has decided that you need to be removed. Permanently.

Can you pit your skills against the king's armies long enough to face the king, one on one?

Before we begin, let's talk about some important rules to go by.

## Do not rush

Do not rush through this chapter. Take your time and read carefully. Following instructions is a vital skill. Creativity is important, yes, but a creative person who will not/cannot follow instructions is not a hire-able individual. All the talent in the world is useless if it is not a disciplined talent. A disciplined talent knows what the expectations are, how to work with others, and how to provide the customer with what they want.

## Become a researcher

A good developer is a developer that does the work, does the research, and knows how and where to search for answers to questions. There are numerous places on the internet to do research for coding projects. Here are just a few that we suggest.

1. [StackOverflow](https://stackoverflow.com/)
2. [Pygame Community Edition Documentation](https://pyga.me/docs/)
3. [RealPython](https://realpython.com/)
4. [GeeksForGeeks](https://www.geeksforgeeks.org/)

## Avoid copy and paste if you can
Using copy/paste to all your code will most likely not be a very good learning experience for you. You will learn more and become more independent as a programmer if you read the code and write the code and review the code. **Read, write, review.** Try to avoid copy/paste as much as possible, but that does not mean copy/pasting code is wrong. Just keep it to a minimum.

## By the end of this lesson

By the end of this lesson you should have a pygame window open that has an alligator (our hero), drawn in the upper left hand corner, wading in water. The window size we are going for will be `960 x 720` (our little `320 x 240` game surface, stretched 3 times).

_[Picture coming soon: Gator in upper left]_
<!-- image pending John's OK: ../static/images/gator_drawn_to_screen_first_time_small.png -->

_You should see your gator in the upper left hand corner of the window._

## Learning to read the documentation

I will give you as much step by step guidance as I think you need as we go through this process together, however, as a budding developer you also will need to learn the skill of reading _documentation_ on your own while troubleshooting your code. This is a skill that is obtained over time and with trial and error.

I will try to keep this to a minimum as we begin our project, but as you dive deeper into the project, the opportunities for you to go directly to the documentation online for pygame will increase. My goal is not just to help you develop a game for the fun of it, but to teach you how to troubleshoot problems successfully on your own. I think this will be very beneficial for you. And if you stick with it, I KNOW this will be beneficial for you. Let's begin!

## Installing pip and pygame-ce

You will need to make sure that two technologies are installed on your system before you can begin. They are: `pip` and `pygame-ce`.

Here is the first documentation link I want you to know. It helps you know how to install `pip` if you do not already have it, and gives you loads of information on it.

**`pip` documentation:** [https://pip.pypa.io/en/stable/getting-started/](https://pip.pypa.io/en/stable/getting-started/)

What is pip? In short: <mark>**pip** is a package manager for Python packages, or modules.</mark> If you would like some beginner information on pip, then [Click Here](https://www.w3schools.com/python/python_pip.asp). Good news: `pip` comes with every Python 3.13 installer from [python.org](https://www.python.org/downloads/), so you almost certainly have it already.

`pygame-ce` is a library that is full of modules, functions, classes, you name it, that can help assist us in creating video games. The `ce` stands for **Community Edition**. It is the version of Pygame that the Pygame community keeps up to date, and it works with the newest versions of Python. Here is the `pygame-ce` documentation site I want you to save for your own resources.

**`pygame-ce` documentation:** [https://pyga.me/docs/](https://pyga.me/docs/)

> [!NOTE]
> **Same code, new name.** You install the Community Edition with the name `pygame-ce`, but in your code you still type `import pygame`. Nothing else changes.

**Super Important Message:** Remember, we are installing software here. Remember the rules for installing software given at the very beginning of this text, and make sure you have the user privileges needed to install the software.

We will do the actual installing in **Step 2**, right after we make our project folder.

## Scaffolding the game

Let's now begin the process of creating a game scaffold. We want to see results along the way as we do this. Seeing results increases our motivation and our focus.

## Editing the code

Every code block that goes into a file starts with a comment on line 1 that tells you **which file** it belongs in, written as the path from our root project folder, `project_1`. For example:

```python
# project_1/main.py
```

means "this code goes in the `main.py` file that sits right inside `project_1`."

In this lesson and in the following lessons to come, when we create a brand new file where all the code content is new, you will see a comment near the top of the code block that looks like this:

```python
# project_1/main.py
# All this code is NEW!
```

When _returning_ to a Python file to edit it further, there are some new lines you will need to enter in _around_ the old one, and sometimes you will need to delete old lines and replace them with new lines. When this happens the code block will look something like this:

```python
# project_1/example.py
# --snip--
def foo(self):
    line 1 code goes here
    line 2 code goes here # NEW!
# --snip--
```

You only need to add in the lines with the **`# NEW!`** comment at the end.

`# --snip--` means that there is code above and below this section that we don't want to print out on the page in order to save space.

> [!TIP]
> **Watch the indentation.** We show methods indented the way they sit inside their class (4 spaces for the `def` line, 8 spaces for the code inside it). Make your code line up the same way.

## Begin step by step

### Step 1: Create the root project folder

Open your IDE and create a directory on your computer named: `project_1`. You want this directory to be the root directory for your project.

Open this directory as your root directory in your IDE. In VS Code, choose **File > Open Folder...** and pick `project_1`. Then open a terminal inside VS Code with **View > Terminal**. The terminal will already be sitting inside your `project_1` folder.

### Step 2: Create a virtual environment and install pygame-ce

A _virtual environment_ is a little bubble for this project. Whatever we install inside the bubble stays inside the bubble, so it cannot clash with other Python projects on your computer. It also means the install commands below will work the same way for everyone.

**Windows users only (one time):** PowerShell may refuse to turn on the bubble with an error that says _"running scripts is disabled on this system."_ Run this command once. You do **not** need to be an administrator for it, because it only changes the setting for your own user account. If it asks you to confirm, type `Y` and hit Enter.

```console
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Now create the bubble. Make sure your terminal is inside `project_1`.

```console
## Windows (PowerShell in VS Code)
py -3.13 -m venv .venv

## macOS
python3.13 -m venv .venv
```

Next, turn the bubble on (we call this _activating_ it).

```console
## Windows (PowerShell in VS Code)
.venv\Scripts\Activate.ps1

## macOS
source .venv/bin/activate
```

You will now see `(.venv)` at the start of your terminal prompt. From here on, the `python` and `pip` commands are the same on every computer, because they point to the Python inside the bubble.

> [!TIP]
> **VS Code tip:** Press `CTRL + SHIFT + P` (`COMMAND + SHIFT + P` on macOS), type **Python: Select Interpreter**, and choose the one that shows `.venv`. Now every new terminal you open in this folder will turn the bubble on for you, and the Run button will use the right Python.

Now we install the Community Edition of Pygame.

```console
python -m pip install --upgrade pip
python -m pip uninstall pygame
python -m pip install pygame-ce
```

> [!WARNING]
> **Why uninstall `pygame` first?** The original `pygame` and `pygame-ce` both use the same folder name (`pygame`), so they cannot live together. In a brand new bubble the uninstall command will just say _"Skipping pygame as it is not installed."_ That is fine. It is there in case an older copy snuck in.

Let's make sure it worked. Type the following:

```console
python -m pygame.examples.aliens
```

A small game window should open. (Close it whenever you like.) In your terminal you should also see a line that starts with `pygame-ce 2.5`. If you see that, then `pygame-ce` is installed and we are ready to run!

> [!NOTE]
> **Note:** _Still Having difficulty installing?_ Do a web search for the exact error message you see, in quotes, and do some research. If you are in a class, let your instructor know what the error says.

**Special Note for Mac Users**: On macOS the plain `python` command may not exist at all until your bubble is turned on. That is why we used `python3.13` to build the bubble. Once you see `(.venv)`, plain `python` works.

**Every time you come back to this project, turn the bubble on first** (or let VS Code do it for you with the tip above).

### Step 3: The images folder and main.py

We are going to create a folder in our root directory named: `images` this will hold image data for our game. Do this now.

Next, you will create a Python file named: `main.py` This will be the main application that uses other Python files as resources for our game. Make absolutely sure that your `main.py` is NOT inside your `images` folder. Your project directory tree should look like this, more or less.

<pre class="console">
project_1/
├── .venv/
├── main.py
└── images/
    └── image files go here. We do not have any yet.
</pre>

### The spritesheets we will use

Now it is time to download the image files we will use for our game. Here are the three image files: `gator.png`, `fireball.png`, and `enemy_gator.png`

![gator.png](../project%201/end_of_lesson_one_results/images/gator.png) ![fireball.png](../project%201/end_of_lesson_one_results/images/fireball.png) ![enemy_gator.png](../project%201/end_of_lesson_one_results/images/enemy_gator.png)

To Download images: [Click image files here!](../project%201/end_of_lesson_one_results/images/)

This link opens a folder on GitHub. Click on one of the image files, then click the **Download raw file** button (the small arrow pointing down, on the right side above the picture). Do this for all three files and move them into your `images` folder.

You MUST name these files: `gator.png`, `fireball.png` and `enemy_gator.png` respectively.

### Step 4: The game scaffold

Next, we place the following code into our `main.py` file.

```python
# project_1/main.py
# All this code is NEW!

import sys, pygame

class Game:
    # The root class that handles the game.
    def __init__(self):
        # Initialize the game assets.
        pygame.init()
        self.screen = pygame.display.set_mode((320, 240))
        pygame.display.set_caption("Gator Invader")

        self.running = True
        self.pause = False

        # Has the play button been pressed and are we in "play mode"?
        self.game_active = True

        # Game clock
        self.clock = pygame.time.Clock()

    def _check_events(self):
        # Respond to the keyboard and the mouse.

        # This allows us to quit the game when we hit the
        # window 'close' button.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

    def _check_key_down_events(self, event):
        # Control logic for when a key is pressed.
        pass

    def _check_key_up_events(self, event):
        # Control logic for when a key is released.
        pass

    def update(self):
        """Controls the updating of screen items, such as coordinates
        and other properties that need to be updated each time a new
        frame is ready to be drawn."""
        pass

    def _draw_items(self):
        # Draw the game items to the screen.
        pygame.display.flip()

    def run(self):
        while True:
            # You may see older programs use `while 1:` here because
            # it used to run a hair faster. In Python 3, `while True:`
            # runs exactly as fast, and it is easier to read. :-)
            self._check_events()
            self.update()
            self._draw_items()

            # Set the default FPS to 60 frames per second.
            # Don't put too much hope in that this will
            # work all the time. It 'kind-of' works. :-)
            self.clock.tick(60)

            if not self.running:
                break

            # See how amazingly readable this run() method is?
            # this is again, the beauty of code clarity that comes
            # with using functions.

### Main Program ###############

if __name__ == "__main__":
    game = Game() # create the Game instance
    game.run() # run the main loop. That is it! See the power of OOP!
```

Run the program. In VS Code, click the **Run Python File** button (the triangle in the upper right) while `main.py` is open, or type `python main.py` in the terminal.

Check through the code above for typos and Indentation errors. **Typos will be the number one sources of all coding problems you have in this project!** Just count on it.

### Explanation of the scaffold

#### Importing the system module

We need the `sys` module because we want the ability to exit our program _nicely_. We use the functionality of this in the `_check_events()` method.

#### Importing pygame

In order to use `pygame`, you must import it. Simple huh? :smiley:

#### Initializing pygame

You MUST, MUST, MUST always have this be the first line of your main classes' `__init__()` method in order to use `pygame` successfully. 

Here is a link that gives you more information about `pygame.init()`. [Click Here!](https://pyga.me/docs/tutorials/en/import-init.html)

#### Setting the display mode and captions

Next, we set the display mode and the captions. Here is the really cool part. For now, our display is only 320 X 240 pixels in size. We are going to draw our entire game to this window, and then when we are done, we will stretch everything by a factor of 3. 

This means that our game will be doing less work in drawing, but our results will look larger than they really are. It is possible to go full screen, but in this project I felt it would be easier to learn how to do things in a window of a fixed size. Later, after we are done with this project, if you want to make your own game full screen, then go for it.

When you run the program, you should get a small window that looks like this.

_[Picture coming soon: Initial Gator Invader Window]_
<!-- image pending John's OK: ../static/images/gator_invader_initial.png -->

Such a cool little window! Do you see now why pygame is useful? It drastically cuts down on the work you and I would have to do in order to get these same results. But wait! There is a whole lot more to come!

#### The main file

Our `run()` method is beautifully simple. "While the game is running, then check your keyboard and mouse events, update your items, and then draw all your game items to the screen."

#### The game class

Our Game instance right now has several attributes. It will have more very shortly. These attributes are: `self.clock`, `self.screen`, `self.running`, `self.pause`, and `self.game_active`.

`self.clock` allows us to create a timing clock. A video game is a ballet that MUST obey a rhythm. 60 frames per second (60 fps) is what we are striving for here. If a game does not obey a rhythm, it is going to be no fun at all.

`self.screen` is the main window that we draw to. This is pretty self explanatory.

`running`, `pause`, and `game_active` are different, even though it may look like they have similarities.

`running` lets us know if our game is running. Do we even have a window? Pretty simple.

`pause` is a feature we will implement when we want to pause the game play. When we pause a game, however, it is still active, it's just paused.

`game_active` is used for a splash screen and/or button for the user to select before the game starts. So in this mode, if `game_active = False` then the game is running, but game play has not begun. The user needs to choose to start the game. For now we leave it set to `True`. We will switch it to `False` in the very last lesson, when we build our Play button.

## The settings class

<!-- image pending John's OK: ../static/images/gears_small.png -->

Now we are going to make a `settings.py` file where we will create a `Settings` class. This is the class object that will hold many of the game's settings. I have decided to create **ALL** the game settings at once. 

This does make the file longer and we will need to wait before everything is fully explained, but it will ultimately make this process easier, since we won't have to jump back and forth between the settings class to constantly update it. We will already be doing that enough with all the other files in this project. So, I am cutting corners where I think it is best appropriate. :smiley:

### Step 5: settings.py

Create a Python file named: `settings.py`. Make sure it is NOT in the images folder. Then add the following, _completed settings code block_ to your `settings.py` file.

<!-- image pending John's OK: ../static/images/settings.py.png -->

```python
# project_1/settings.py
# All this code is NEW!

class Settings:
    # A class to manage game settings
    def __init__(self):

        # Screen Settings
        self.screen_width = 320
        self.screen_height = 240

        self.screen_padding_right = 5
        self.screen_padding_left = 5
        self.screen_padding_top = 5
        self.screen_padding_bottom = 5

        # Abbreviations for the padding we created above.
        self.tp, self.rp, self.bp, self.lp = (
            self.screen_padding_top,
            self.screen_padding_right,
            self.screen_padding_bottom,
            self.screen_padding_left,
        )

        # Our final window will be 3 times the size of the original.
        self.scale_factor = 3
        self.scale_size = self.set_scaled_dimensions(self.scale_factor)

        # Color modes
        self.water_color = (0, 92, 230)
        self.bg_color = self.water_color
        self.alpha_color = (255, 0, 255)
        self.white = (255, 255, 255)
        self.midnight = (30, 30, 30)

        # Fonts
        """ Attribution
        Press Start 2P by codeman38 (Cody "CodeMan38" Boisclair)
        https://www.fontspace.com/codeman38
        """
        self.game_font = "PressStart2P"
        self.game_font_file = "PressStart2P-Regular.ttf"
        self.score_board_font_size = 8
        self.button_font_size = 24
        self.button_width, self.button_height = 300, 60
        self.button_color = (0, 135, 0)
        self.button_text_color = (255, 255, 255)

        # Scoreboard settings
        self.red_enemy_pts = 50
        self.purple_enemy_pts = 100
        self.blue_enemy_pts = 150

        self.red_enemy_hit_by_fireball = 10
        self.purple_enemy_hit_by_fireball = 20
        self.blue_enemy_hit_by_fireball = 30

        # The panel contains the points awarded, and
        # a visual set of icons for the number
        # of lives remaining.
        self.bg_panel_color = (200, 200, 200)
        self.bg_panel_width = self.screen_width
        self.bg_panel_height = 20

        # Game Speed Settings
        self.frame_rate = 60

        # Gator Settings
        self.GATOR_NOT_MOVING = 0
        self.GATOR_MOVING_UP = 1
        self.GATOR_MOVING_RIGHT = 2
        self.GATOR_MOVING_DOWN = 3
        self.GATOR_MOVING_LEFT = 4

        self.gator_width = 32
        self.gator_height = 12
        self.gator_scale_factor = 1
        self.gator_icon_scale_factor = self.gator_scale_factor / 1.2

        # Gator Speeds
        self.gator_left_right_speed = 4
        self.gator_up_down_speed = 3

        # Gator Lives
        self.max_lives = 3

        # Icon Gap
        self.gator_icon_gap = 5

        # enemy gator settings
        self.enemy_width = 32
        self.enemy_height = 23
        self.enemy_scale_factor = 1

        # enemy speeds
        self.enemy_horiz_speed = 1
        self.enemy_vert_speed = 1

        self.fleet_direction = 1
        self.advance_fleet_forward = False
        self.enemy_left_boundary = self.gator_width // 2

        self.mouth_open_index = 5

        self.ENEMY_RED = 0
        self.ENEMY_PURPLE = 1
        self.ENEMY_BLUE = 2
        self.ENEMY_DEAD = -1

        # fireball settings
        self.max_fire_balls = 5
        self.fire_ball_width = 16
        self.fire_ball_height = 8
        self.fire_ball_hit_width = 14
        self.fire_ball_hit_height = 14
        self.fire_ball_speed = 5
        self.fire_ball_animation_interval = 0.1

        # Time interval where the gator's mouth is open
        # when it shoots a fireball.
        self.mouth_open_interval = 0.25

        # Screen boundary settings
        self.left_boundary = 10
        self.right_boundary = self.screen_width
        self.middle_boundary = self.right_boundary // 2
        self.top_boundary = self.bg_panel_height + self.screen_padding_top
        self.bottom_boundary = self.screen_height - self.bg_panel_height

    @property
    def dimensions(self):
        return (self.screen_width, self.screen_height)

    def set_scaled_dimensions(self, scale):
        scale = max(scale, 1)
        return (scale * self.screen_width, scale * self.screen_height)
```

> [!NOTE]
> **What changed from the printed book?** In the printed book, `Settings` also opened the game window. Two different files opening the same window is confusing, so now `Settings` only _stores_ numbers and colors, and `main.py` is the only file that opens the window. That is why it is `Settings()` with empty parentheses in the next step. We also added `game_font_file`, which we will use in Lesson 8.

Now, return to `main.py` and add in the following items.

The phrase: `--snip--` means that there is other code that is there, but there is no reason to show it. It should just take up too much space on the page. Make sure your TABS and spacing do not get messed up. This is also a common source of error for new learners.

> [!NOTE]
> **Note**: Look for the sections of code that have the **`NEW`** comment in them. This is the only code you have to add into your file.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
import sys, pygame
from settings import Settings # NEW

class Game:
    # The root class that handles the game.
    def __init__(self):
        # Initialize the game assets.
        pygame.init()
        self.settings = Settings() # NEW

        # we replace the hardwired (320, 240) with the values stored
        # in the settings instance
        self.screen = pygame.display.set_mode(self.settings.scale_size) # NEW

        # The surface is what we will draw to. Before we scale it, it will
        # always be 320 x 240. It will be AFTER we draw all items to the
        # surface that we scale it!
        self.surface = pygame.Surface(
            (self.settings.screen_width, self.settings.screen_height)
        ) # NEW

        pygame.display.set_caption("Gator Invader")
        # --snip--

    def _draw_items(self):
        # fill the screen with water from settings!
        self.surface.fill(self.settings.bg_color) # NEW!

        """
        What does it mean to 'blit'? The word blit in the realm of computer
        science, means to rapidly move or copy a block of data that is in
        memory. This is how graphics are drawn to the screen, with a blit
        process.
        """
        self.screen.blit(
            pygame.transform.scale(self.surface, self.settings.scale_size),
            (0, 0)
        ) # NEW!
        pygame.display.flip()

    # --snip--
```

> [!WARNING]
> Keep `pygame.display.flip()` as the **last** line of `_draw_items()`. It is the line that actually shows everything we drew. Without it, your window stays black.

So... What is the difference here between `self.screen` and `self.surface`? Glad you asked. I guess I should try to explain that.

`self.screen` is the final window that we will show to everyone. It is already scaled up to the scale size we want. However, we want to do as minimal drawing as possible. That is where `self.surface` comes in.

We keep the surface at a standard 320 x 240 size, then draw all the game elements that we want to IT instead. Finally, once all that drawing is done, we scale it up (a very fast process by the way) and load it into the screen. 

Ultimately this means that we only have to use the `scale()` function once, instead of having to scale up every single image (sprite) in our game. So creating a surface to draw to that is smaller is a very smart idea! I hope that makes sense to you.

## Scaling the screen up

And now the pièce de résistance! (peace-day-resis-tahns) Run our program and see the magic!

**Time To Start Digging!** You are encouraged now to check out the documentation for `transform.scale()` on your own at the following link: [transform.scale()](https://pyga.me/docs/ref/transform.html#pygame.transform.scale)

_[Picture coming soon: Gator Invader Scaled Up]_
<!-- image pending John's OK: ../static/images/gator_invader_scaled_up.png -->

_A field of clean blue water!_

So, how cool is that?! :smiley:

## Time for our hero

<!-- image pending John's OK: ../static/images/single_gator.py.png -->

And now the moment we have been waiting for. It is time to draw our hero to the screen! (I hear thunderous applause as I take a bow.) You will need to have the `gator.png` file that comes with this text.

![gator.png](../project%201/end_of_lesson_one_results/images/gator.png)

The image you are seeing is called a _spritesheet_. A **spritesheet** is a single image file that contains the images (sprites) that you need as assets for your game. In the olden days of video game programming, all the sprites the game would use would go into a single spritesheet. This is how things mostly worked on the classic 8-bit _Nintendo Entertainment System<sup>TM</sup>_ or NES [^1] for short.

For our purposes, we put the only two frames we will need on this spritesheet, which for now we will just call a _sheet_. They are mouth open and mouth closed. 

The _pinkish_ color is magenta. Magenta is considered, by many game developers to be an ideal _alpha_ color. That is to say, it is the color we ignore and do not draw to get the effect of transparency. The RGB (red-green-blue) value of this shade of magenta is (255, 0, 255).

### Step 6: gator.py

Next, we begin our `gator.py` file where all the logic will go for our hero. Here is the scaffold. Get ready! This is a lot at once, and we will need time to digest it.

<!-- image pending John's OK: ../static/images/gator.py.png -->

```python
# project_1/gator.py
# This entire code block is NEW!

import os, pygame
from pygame.sprite import Sprite

class Gator(Sprite):
    # A class that represents our hero.
    def __init__(self, game_instance):
        super().__init__()
        # By getting a memory copy of the game_instance settings,
        # our gator can now have access to the settings that it
        # needs. Cool huh? Remember, this is just memory copy.
        # we are not actually creating a whole new settings object.
        # that would be a tragic waste of memory.
        self.settings = game_instance.settings

        # We do not need the screen, just the surface to draw to.
        # This is why we pass in a reference to our game instance
        # so that we can get access to draw to its surface.
        self.surface = game_instance.surface

        # The sheet is one image that contains both sub-images of 
        # our gator. Mouth opened and mouth closed.

        # os.path.join is recommended for you to use. Why?
        # because it is system independent. This means that this
        # should work on Windows, macOS and Linux file systems.
        # without os.path.join, you will have to customize your own
        # path data for each system your users will use.
        # that is a total bummer dude!
        self.sheet = pygame.image.load(os.path.join("images", "gator.png"))

        # Each individual image will be called a frame. We grab each frame
        # and place them into a list.
        # frame[0] is mouth closed.
        # frame[1] is mouth opened.
        self.frames = [
            self.get_image(
                0, # the first gator is column 0
                0, # row 0
                self.settings.gator_width,
                self.settings.gator_height,
                1,
                self.settings.alpha_color,
            ),
            self.get_image(
                0, # the second gator is column 0
                1, # row 1
                self.settings.gator_width,
                self.settings.gator_height,
                1,
                self.settings.alpha_color,
            ),
        ]

        # This is going to be used when we create gator icons
        # that display how many lives we have left.
        self.image = self.get_image(
            0,
            1,
            self.settings.gator_width,
            self.settings.gator_height,
            self.settings.gator_icon_scale_factor,
            self.settings.alpha_color,
        )

        # A rectangle is different than the image. The rectangle is
        # the mathematical entity that is needed to draw the image
        # to an actual location on the screen. Also, we use the 
        # rectangle for enemy hit data. If an enemy hits our
        # hero or a projectile hits our hero, this is why
        # we need the self.rect attribute.
        self.rect = self.frames[0].get_rect()

    # Our own customized, handy, dandy, get_image() method. This will
    # extract each image frame from our spritesheet.
    def get_image(self, col_x, row_y, width, height, scale, color):
        # Notice that it is possible to SCALE the image in this method,
        # but we are going to use a value of 1, because we don't need
        # to do this.
        
        # The colorkey (or color parameter) is the alpha_color. 
        # It is the magenta value that
        # we are going to ignore. This is how we get transparency.

        image = pygame.Surface((width, height)).convert_alpha()
        image.blit(
            self.sheet, (0, 0), ((col_x * width), (row_y * height), width, height)
        )
        image = pygame.transform.scale(image, (width * scale, height * scale))
        image.set_colorkey(color)

        return image

    def update(self):
        # for now, do nothing.
        pass

    def blitme(self):
        # We customize our own blit method and call it 'blitme' because
        # that is cute.
        self.surface.blit(self.frames[0], self.rect)

        # self.frames[0] contains the image to be drawn.
        # self.rect holds the location data and width/height data
        # on where and how to draw it.

        # For now, we have no animation, and only draw self.frames[0]
        # to the surface.
```

## Gator class explanation

So I've taken the time to add very detailed comments into the code block above. If you did not read this section carefully, go back and read it carefully! It's all there. Hopefully these comments explain the "_why_" behind the code.

## Creating and drawing our gator

Now we are going to create and draw our gator to our window. Let's go through the logic first step by step.

1. Add a gator instance as an attribute of our Game class.
2. Pass the game_instance into this gator instance so it can copy the settings location and the surface memory location.
3. Implement the gator's built-in `blitme()` method into the game's `_draw_items()` method so that the gator actually draws to the screen.
4. When editing the `main.py` file, look for any part of the code block below that has the **`# NEW`** comment at the end of the line. This is the only code you need to add in to your file.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
import sys, pygame
from settings import Settings
from gator import Gator # NEW

class Game:
    # The root class that handles the game.
    def __init__(self):
        # --snip--
        self.running = True
        self.pause = False

        # Has the play button been pressed and are we in "play mode"?
        self.game_active = True

        # Create the hero
        self.gator = Gator(self) # NEW

        # Game clock
        self.clock = pygame.time.Clock()

    # --snip--

    def _draw_items(self):
        self.surface.fill(self.settings.bg_color)
        self.gator.blitme() # NEW
        self.screen.blit(
            pygame.transform.scale(self.surface, self.settings.scale_size),
            (0, 0),
        )
        pygame.display.flip()

    # --snip--
```

> [!NOTE]
> **Order matters.** `self.gator = Gator(self)` must come _after_ the lines that create `self.screen` and `self.surface`. The gator needs the surface to draw on, and Pygame needs a window before it can prepare images.

Ok, that should be it. Let's see how we did.

_[Picture coming soon: Gator Drawn To Screen First Time]_
<!-- image pending John's OK: ../static/images/gator_drawn_to_screen_first_time_small.png -->

Nice! There he is! Job well done! So, how would we change the gator's location on the screen? Easy! Just change the x and y components of its corresponding `rect` attribute.

## Lesson Checkpoint

Before you move on to Lesson 2, make sure **all** of these work:

- [ ] `(.venv)` shows at the start of your terminal prompt (or VS Code is using the `.venv` interpreter).
- [ ] When you run `main.py`, the terminal prints a line that starts with `pygame-ce 2.5`.
- [ ] A window titled **Gator Invader** opens, and it is `960 x 720`, filled with blue water.
- [ ] Our green gator hero is drawn in the upper left-hand corner, with no pink box around him.
- [ ] Clicking the window's close button closes the game.

Your project should now look like this (the `.venv` and `__pycache__` folders are not shown):

<pre class="console">
project_1/
├── gator.py
├── main.py
├── settings.py
└── images/
    ├── enemy_gator.png
    ├── fireball.png
    └── gator.png
</pre>

You can compare your files with ours in the [end of lesson one results](../project%201/end_of_lesson_one_results/) folder. (Ours may have a few extra comments. That is fine.)

## Common Mistakes

> [!WARNING]
> **Common Mistakes (and how to fix them)**
>
> * **`ModuleNotFoundError: No module named 'pygame'`.** Your virtual environment is not on, or VS Code is using a different Python. Look for `(.venv)` in the prompt, and use **Python: Select Interpreter** to pick `.venv`. Then run `python -m pip install pygame-ce` again.
> * **The terminal prints `pygame 2.x` instead of `pygame-ce 2.5`.** The old `pygame` is installed. Run `python -m pip uninstall pygame pygame-ce`, then `python -m pip install pygame-ce`.
> * **"running scripts is disabled on this system" (Windows).** Run the `Set-ExecutionPolicy ... -Scope CurrentUser` command from Step 2.
> * **`FileNotFoundError: No file 'images/gator.png' found in working directory`.** Python looks for the `images` folder starting from the folder you ran the game from. Open the `project_1` folder itself in VS Code (File > Open Folder), check that the file is named exactly `gator.png` (not `gator (1).png`), and that it is inside `images`.
> * **`TypeError: Settings.__init__() takes 1 positional argument but 2 were given`.** You typed `Settings(self)`. It is `Settings()` now, with nothing in the parentheses.
> * **`pygame.error: No video mode has been set`** (or **`cannot convert without pygame.display initialized`**). The `Gator(self)` line is above the `set_mode()` line. Move it below.
> * **`IndentationError` or `unindent does not match any outer indentation level`.** Every method inside `class Game:` must line up 4 spaces in, and the code inside each method 8 spaces in. Do not mix tabs and spaces.
> * **The window opens but stays black.** `pygame.display.flip()` is missing, or it is not the last line of `_draw_items()`.
> * **The gator has a pink box around him.** The `set_colorkey(color)` line is missing from `get_image()`, or `alpha_color` in `settings.py` is not exactly `(255, 0, 255)`.

## Beyond Python

### The screen coordinate system

If you have taken an Algebra class then you were most likely taught that the origin (0, 0) is located at the dead center (middle). Traveling to the right is to travel in the positive x direction, to the left is the negative x direction, upwards is the positive y direction, and downwards is the negative y direction.

Um... That does not, quite, work here. Not in video game programming.

You see the origin (0, 0) is located.. Are you ready? At the upper left-hand corner of the screen. Here is an illustration of how the screen coordinate system works.

### Drawing to a screen

_[Picture coming soon: Drawing To A Screen]_
<!-- image pending John's OK: ../static/images/chp_010_drawing_to_a_screen.png -->

Study the following diagram of a screen and how it is oriented. Consider the point located at `(x1, y1)`. 

If `x1` is updated like so: `x1 = x1 + 2`, then the point moves to the right.

If `x1` is updated like so: `x1 = x1 - 2`, then the point moves to the left.

If `y1` is updated like so: `y1 = y1 + 2`, then the point moves downward.

If `y1` is updated like so: `y1 = y1 - 2`, then the point moves upward.

## Challenge

**Challenge 1:** Can you, on your own, change the x and y coordinates of the gator's `rect` object, so that the gator is drawn exactly in the center of the screen?

**Challenge 2:** Can you re-write the code so that two different colored rectangles are drawn to the screen? The left hand rectangle is blue (like the water) and the right-hand rectangle is a darker blue (or any other color you prefer really).

Here is a link you can go to, to research how RGB and HEX colors work. [Color Codes: What's the Difference Between Hex, RGB, and HSL?](https://www.maketecheasier.com/difference-between-hex-rgb-hsl/)

**Challenge 3:** 

Try the following website: https://www.piskelapp.com/, and create your own gator spritesheet. Then, import your spritesheet into the program and see if you can get it to draw to the screen.

## Summary

Do not proceed to the next lesson until you have all the code you created from the lesson up and working correctly. Remember, our verse in this lesson is about counting the cost. It takes work to do something well! Keep at it!

In this lesson we began creating our own video game. So exciting! There are some important lessons that come with this process. We will list them here.

1. You must be responsible to read and follow the directions carefully.
2. A good developer is a developer that does the work, does the research, and knows how and where to search for answers to questions.
3. Copy/Paste only is a very poor way to program and does not promote the learning process. You will learn more and become more independent as a programmer if you read the code and write the code. Avoid copy/paste as much as possible. It is always a temptation to take the easier route. Try to avoid this as much as possible if you are serious about honing your skills in software development.
4. `pygame` is a software library that contains modules, classes, function, and other resources that greatly simplify the video game development process.
5. In order to draw an image to the screen with `pygame` you need three important things. One, you need the image data, Two, you need a rectangle which contains the dimensions and location of the image data, Three, you need an (x, y) coordinate (a location) to draw an image to.
6. The screen coordinate system is fundamentally different from the cartesian coordinate system that you and I learned in algebra class.
7. `blit` is a term which means copying and moving a block of data from one memory location to another location in memory.
8. As a custom in this text, when we create our own image objects, we will name our drawing functions `blitme`. There are exceptions to this, but this is a good primary rule.
9. `pygame.transform` is a module that contains a lot of very nice drawing and transformation tools. I highly recommend you go to the documentation given in this lesson and give it a read through on this module. In this module, we focused on the `scale()` function that comes with the `transform` module.

**Projected Lesson Read Time: Relative To The Learner**

&#169; 2025 LogosTeach - All Rights Reserved

[^1]: https://en.wikipedia.org/wiki/Nintendo_Entertainment_System
