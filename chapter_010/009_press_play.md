---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-12-06
chapter_number: 10
lesson_number: 9
lesson_title: Press Play
---

# Press Play

> [!NOTE]
> **Note:** Make sure to try each of these code snippets below on your own. Don't just read. Do! You will learn more from typing the code and making mistakes along the way than you will from just reading.

> [!IMPORTANT]
> **Updated Lesson (December 2026).** This online version of the lesson replaces the printed textbook version. Every step was re-tested with **Python 3.13** and **pygame-ce 2.5** (2.5.8), the Community Edition of Pygame. If the textbook and this page disagree, follow this page.

## Lesson Outline

- [Press Play](#press-play)
  - [Lesson Outline](#lesson-outline)
  - [Introduction](#introduction)
  - [Only run when game active](#only-run-when-game-active)
  - [A button class](#a-button-class)
  - [Import button class and create play button](#import-button-class-and-create-play-button)
  - [Make game active when press play](#make-game-active-when-press-play)
  - [Check play button](#check-play-button)
  - [When the hero dies](#when-the-hero-dies)
  - [Lesson Checkpoint](#lesson-checkpoint)
  - [Common Mistakes](#common-mistakes)
  - [Beyond Python](#beyond-python)
    - [Exploring UI and Game Development](#exploring-ui-and-game-development)
  - [Challenge](#challenge)
  - [Summary](#summary)

## Introduction

Colossians 3:23-24 (NKJV) - "And whatever you do, do it heartily, as to the Lord and not to men, knowing that from the Lord you will receive the reward of the inheritance; for you serve the Lord Christ."

Creativity, Stewardship, Making things accessible and welcoming to others. The act of creating a button is about designing something functional and inviting which aligns with our Lord's desire to use the talents He has given us to serve others and care for our brothers and sisters in Christ.

Here we are now on our final lesson. In this lesson, we are going to create a play button for the user to press to begin the game. When the hero loses all his lives, the game will reset, preserving the high score, and the play button will appear again on the screen for the user to play again if he or she chooses.

> [!NOTE]
> **Note:** Some of the lines of code in this lesson are _loooooong._ This means that that line will break to a new line. This is only because the code is being printed out into a document of limited width. In your code editor, for those lines that break, it will be preferable if you type the long lines in a single line.

## Only run when game active

Before we can create our button, we have to first alter our `run()` method slightly so that the `update()` method will only run when `pause == False` and `game_active == True`.

When we began this little adventure we originally set `game_active` to `True`. Go back into the `__init__()` method of the `main.py` file and change the value from `self.game_active = True` to `self.game_active = False`.

## A button class

Let's create a class for our play button. Conveniently enough, we will name this file `button.py`.

<!-- image pending John's OK: ../static/images/button.py.png -->

```python
# project_1/button.py
# This code block is all NEW !

import os
import pygame.font

class Button:
    """A clickable box with words on it, like our Play button."""

    def __init__(self, game_instance, msg):
        # The button lives on the big SCREEN, not the small surface.
        self.surface = game_instance.screen
        self.surface_rect = self.surface.get_rect()
        self.settings = game_instance.settings

        self.width, self.height = self.settings.button_width, self.settings.button_height
        self.button_color = self.settings.button_color
        self.text_color = self.settings.button_text_color

        font_path = os.path.join("fonts", self.settings.game_font_file)
        if os.path.exists(font_path):
            self.font = pygame.font.Font(font_path, self.settings.button_font_size)
        else:
            self.font = pygame.font.SysFont(
                self.settings.game_font, self.settings.button_font_size
            )

        # A green box, parked in the middle of the window.
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.surface_rect.center

        # The words never change, so we only render them once.
        self._prep_msg(msg)

    def _prep_msg(self, msg):
        self.msg_image = self.font.render(msg, True, self.text_color, self.button_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def blitme(self):
        # Paint the green box first, then lay the words on top of it.
        self.surface.fill(self.button_color, self.rect)
        self.surface.blit(self.msg_image, self.msg_image_rect)
```

So in the `__init__()` method, why do we have the line `self.surface = game_instance.screen` and not `self.surface = game_instance.surface`? Here is the reasoning. The play button is drawn on top of the screen, but it itself is not really _part_ of the screen. It is supposed to vanish when the player presses it and the game begins.

In addition to this, if we drew it to the surface instead of the screen, then when we scale the window size up, the button will _look_ like it is correctly centered, but the play button's rectangle data will be off _in relation to the mouse coordinates._ The rectangle x, y, width and height values will still be set for a much smaller type screen and the player will have to click on a random position in the upper left hand corner of the screen to get the game going. Not an ideal situation.

Therefore, we implement the button size to be the appropriate dimensions of the screen _after_ it has been scaled. This will make the rectangle data for the button match what is needed for the mouse position on the screen when the player clicks on the button.

## Import button class and create play button

Next, we return to `main.py` and import our new Button class.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
from stats import Stats
from scoreboard import Scoreboard
from button import Button # NEW !
```

Now, in the `__init__()` method, we add in the play button instance.

```python
# project_1/main.py
# --snip-- inside __init__()
        # The stats instance must be instantiated first because
        # the scoreboard instance depends upon it.
        self.stats = Stats(self)
        self.score_board = Scoreboard(self)

        # Create the play button instance!
        self.play_button = Button(self, "Play Game!") # NEW !
```

Next, we draw the button to the screen without any of its functionality programmed yet. We just want to make sure the image data is being drawn correctly. Let's go to the `_draw_items()` method next.

```python
# project_1/main.py
# --snip-- inside _draw_items()
        self.score_board.blitme()

        self.screen.blit(
            pygame.transform.scale(self.surface, self.settings.scale_size),
            (0, 0)
        )

        # Draw the play button AFTER the screen blit if the game is not active.
        # This will make sure the button is on top of the game window.
        if not self.game_active:      # NEW !
            self.play_button.blitme() # NEW !

        # flip() stays the very last line.
        pygame.display.flip()
```

Save all your code and run the game, you should see the following, but the game in the background is still running.

_[Picture coming soon: play button drawn]_
<!-- image pending John's OK: ../static/images/play%20button%20drawn.png -->

Next we will tweak how the `update()` method is called by adding in a new condition based upon `self.game_active`. If we had not set this value to `False` at the beginning of this lesson, then we would not see our button.

```python
# project_1/main.py
# --snip-- in the __init__() method
        self.game_active = False # New Update !

# --snip-- in the run() method
    def run(self):
        while True:
            self._check_events()

            # CHANGE this part of the code
            if not self.pause and self.game_active: # NEW !
                self.update()

            self._draw_items()
            self.clock.tick(60)

            if not self.running:
                break
```

This will guarantee that the game will first show our play button, but at this time if the user clicks on the button, nothing happens. Let's fix that now! :smiley:

## Make game active when press play

Next, we want to set the game to active when we click on the button and make the button vanish. To do this, let's first add some new code into our `_check_events()` method. While we are in there, we will also make sure that hits and collisions are only checked while a game is actually being played. (Otherwise a baddie sitting next to our hero on the Play screen could quietly take away lives!)

```python
# project_1/main.py
# --snip--
    def _check_events(self):
        # Respond to the keyboard and the mouse.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.stats.save_high_score()
                sys.exit()

            elif event.type == pygame.MOUSEBUTTONDOWN: # NEW !
                mouse_pos = pygame.mouse.get_pos() # NEW !
                self._check_play_button(mouse_pos) # NEW !

            elif event.type == pygame.KEYDOWN:
                self._check_key_down_events(event)

            elif event.type == pygame.KEYUP:
                self._check_key_up_events(event)

        # Only check hits and collisions while a game is being played.
        if not self.pause and self.game_active: # NEW ! (add `and self.game_active`)
            self.remove_off_screen_fireballs()
            # --snip--
```

## Check play button

Next, we create the `_check_play_button()` method in the `Game` class to handle the click logic.

```python
# project_1/main.py
# This code block is all NEW !
# Add this new method to your Game class.
    def _check_play_button(self, mouse_pos):
        """Did the player click Play? Then let the game begin!"""
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.game_active:
            # A fresh start: full lives, zero points, level 1.
            self.stats.reset_stats()
            self.score_board.prep_score()
            self.score_board.prep_game_level()
            self.score_board.prep_gator_icons()

            # We made center_gator() back in Lesson 2.
            self.gator.center_gator()

            self.game_active = True
            self.pause = False

            # Hide the mouse arrow while we play.
            pygame.mouse.set_visible(False)
```

One more small thing. We do not want the space bar to shoot fireballs while the Play button is showing. Find the space bar section in `_check_key_down_events()`.

```python
# project_1/main.py
# --snip-- inside _check_key_down_events()
        elif event.key == pygame.K_SPACE and not self.pause and self.game_active: # NEW ! (add `and self.game_active`)
            if not self.gator.mouth_open:
                self.gator.mouth_watch.start_timer()
                self.shoot_fire_ball()
```

## When the hero dies

When the hero loses all his lives, the game should be reset, the high score should be saved, and the play button should reappear on the screen by setting the `game_active` attribute back to `False`. Let's create a new method named `reset_game()` and alter our `_lose_a_life()` method a little.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
# --snip--
    def _lose_a_life(self):
        # This section is NEW !
        # Alter your old code to reflect this if-else condition.
        self.stats.reduce_lives_by_number()
        if self.stats.remaining_lives > 0:
            self.score_board.prep_gator_icons()
            self.reset_stage()
        else:
            self.reset_game()

# --snip--
    # This is a NEW class method!
    def reset_game(self):
        self.game_active = False
        self.stats.save_high_score()
        self.stats.reset_stats()
        pygame.mouse.set_visible(True)
        self.reset_stage()
```

Go into `settings.py` and increase the enemy horizontal and vertical speeds so that you can check your code more easily and let the hero lose all his lives to see if the game resets. Save all your files and run the game.

## Lesson Checkpoint

Congratulations! Your game should now do **all** of these things:

- [ ] When the game starts, a green **Play Game!** button sits in the middle of the window, and nothing moves.
- [ ] Clicking the button starts the game and hides the mouse arrow.
- [ ] The gator moves with the arrow keys, stays in his half of the screen, and shoots fireballs with the space bar.
- [ ] Recky takes one hit, Plecky turns into Recky, and Blecky turns into Plecky and then Recky.
- [ ] The score, high score, and gator icons show in the top panel, and the level number shows at the bottom right.
- [ ] You lose a life (and an icon) when a baddie touches our hero or reaches the left boundary.
- [ ] After the third life is lost, the Play button comes back, and the high score is saved.
- [ ] Wiping out the fleet takes you to the next level.

<pre class="console">
project_1/
├── button.py
├── enemy.py
├── fireball.py
├── game_tool_settings.py
├── gator.py
├── guide.py
├── main.py
├── scoreboard.py
├── settings.py
├── stats.py
├── stopwatch.py
├── fonts/
│   └── PressStart2P-Regular.ttf
├── images/
│   ├── enemy_gator.png
│   ├── fireball.png
│   └── gator.png
└── saved_resources/
    └── high_score.txt
</pre>

## Common Mistakes

> [!WARNING]
> **Common Mistakes (and how to fix them)**
>
> * **The Play button never shows up.** `self.game_active` is still `True` in `__init__()`. Change it to `False`.
> * **The button shows up, but the game is already moving behind it.** The `if not self.pause and self.game_active:` line in `run()` is missing.
> * **Clicking the button does nothing.** The `MOUSEBUTTONDOWN` branch is missing from `_check_events()`, or the button is drawn on `game_instance.surface` instead of `game_instance.screen`. (On the small surface, the button's rectangle is in the wrong place for the mouse.)
> * **The button flickers or is hidden behind the game.** Draw the button _after_ `self.screen.blit(...)` and _before_ `pygame.display.flip()`.
> * **After "game over," the mouse arrow is still hidden.** `pygame.mouse.set_visible(True)` is missing from `reset_game()`.
> * **After "game over," the icons, score, or level are wrong on the next game.** `_check_play_button()` must call `reset_stats()` and all three `prep_...()` methods.
> * **`AttributeError: 'Game' object has no attribute 'reset_game'`.** `reset_game()` is indented inside another method. Line it up with the other methods.

## Beyond Python

### Exploring UI and Game Development

Congratulations! Your game is now finished! Buttons are a fundamental part of a user interface (UI), not just in games but in apps and websites too. Let's explore some exciting ways to take your button-making skills beyond Python and Pygame, diving into other tools and concepts used in professional game development and UI design.

**Online Search Topics**

1. Crafting Buttons with HTML and CSS
2. Building Buttons in Game Engines
3. Adding Sound and Feedback to Buttons
4. Designing Accessible Buttons

## Challenge

**Challenge 1:** Instead of using `pygame` to draw the play button, create your own bitmap image of a play button and display this to the game window. Be as minimal or as detailed as you like. Make sure the main feature is still functional. When the user clicks on the button the game begins.

**Challenge 2:** Make the game button bounce up and down a few pixels while being displayed on the screen to give the appearance of anticipation to the player.

**Challenge 3:** Create a new feature, when the user presses the 'p' key on the keyboard, then the game pauses and the word "Paused" appears on the screen. All activity on the screen comes to a stop when the game is paused.

## Summary

In this lesson we learned that..

* Sometimes it is not always advantageous to draw all items at the same proportion. 
* We must also consider mouse coordinates which interact with the final game screen size.
* We can control game play through a button interface.
* `pygame` comes with mouse control methods and features.

**Projected Lesson Read Time: Relative to the student.**

&#169; 2025 LogosTeach - All Rights Reserved
