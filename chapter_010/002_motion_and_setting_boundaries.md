---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-12-06
chapter_number: 10
lesson_number: 2
lesson_title: Motion and Setting Boundaries
---

# Motion and Setting Boundaries

> [!NOTE]
> **Note:** Make sure to try each of these code snippets below on your own. Don't just read. Do! You will learn more from typing the code and making mistakes along the way than you will from just reading.

> [!IMPORTANT]
> **Updated Lesson (December 2026).** This online version of the lesson replaces the printed textbook version. Every step was re-tested with **Python 3.13** and **pygame-ce 2.5** (2.5.8), the Community Edition of Pygame. If the textbook and this page disagree, follow this page.

## Lesson Outline

- [Motion and Setting Boundaries](#motion-and-setting-boundaries)
  - [Lesson Outline](#lesson-outline)
  - [Introduction](#introduction)
  - [A moving image](#a-moving-image)
  - [Using enumerated data types](#using-enumerated-data-types)
  - [The gator update method](#the-gator-update-method)
  - [Stop Gator! Stop!](#stop-gator-stop)
  - [We all need boundaries](#we-all-need-boundaries)
  - [Creating guides](#creating-guides)
  - [Back to boundaries](#back-to-boundaries)
  - [Center the gator](#center-the-gator)
  - [Lesson Checkpoint](#lesson-checkpoint)
  - [Common Mistakes](#common-mistakes)
  - [Beyond Python](#beyond-python)
  - [Challenge](#challenge)
  - [Summary](#summary)

## Introduction

Proverbs 3:19 (NKJV) - "The LORD by wisdom founded the earth; By understanding He established the heavens;"

When God created the heavens and the earth, the seas, the lands, the animals, then us, a people for Himself, He did all things well. When we create something we do so through planning, trial and error, perseverance, going back to the drawing board, trouble-shooting, and being creative. Know the similarities and the differences between the works we produce and the work that God Himself accomplishes for His own good pleasure.

In this lesson we are going to get our gator moving, and then we are going to give him some boundaries. (The fireballs are coming in the next lesson. Patience!)

## A moving image

To get our gator to move, we need to be able respond to keyboard commands. `pygame` has a `pygame.event` object that can handle keyboard and mouse events. It is quite useful. 

So which keys are we going to focus on? Well, there are several that will become important, but for this lesson we are going to focus on the `UP`, `DOWN`, `LEFT`, and `RIGHT` arrow keys, the `q` key (to quit), and the `1` key (for a handy tool we will build). The `SPACEBAR` gets its turn in the next lesson.

_[Picture coming soon: keyboard]_
<!-- image pending John's OK: ../static/images/computer_keyboard.png -->

_Your keyboard layout might be different than the one presented here, but your keyboard will have the keys that we will focus on in this lesson._

## Using enumerated data types

First, let's move into the `settings.py` file and scroll down to the gator settings. We created the full `settings.py` file in the last lesson, so you don't need to add in the following lines. Just check to make sure they are there.

<!-- image pending John's OK: ../static/images/settings.py.png -->

```python
# project_1/settings.py
# Nothing NEW here. Just check that these lines are in __init__().
        self.GATOR_NOT_MOVING = 0
        self.GATOR_MOVING_UP = 1
        self.GATOR_MOVING_RIGHT = 2
        self.GATOR_MOVING_DOWN = 3
        self.GATOR_MOVING_LEFT = 4
```

Now, notice that I am using all upper-case letters for these settings. In programming, these values are called _enums_. <mark>An **enum** stands for an _enumerated type or number_.</mark> In short we give a number a meaning. For example, the value of `0` is attached with the meaning that the gator is not moving. `1` means the gator is moving up, and so on and so forth.  Always treat your enums like *constants*. That is what they are. They are not supposed to change, once they have been initialized. This is why we use upper case letters.

There is nothing sacred about using the numbers 0, 1, 2, 3, 4. The meaning is in the enum itself, not the number. However, I have decided to use the numbers 1, 2, 3, 4 in a clockwise orientation. Up, Right, Down, Left, just like the motion of the hour and minute hands on a clock. This attaches a personal, secondary meaning to these numbers. 

Enums are great! They are going to make our code **SO** much more readable. Can you imagine trying to find the meaning behind the next code block? _[Don't copy/paste it by the way, I'm just trying to give an example of really bad code.]_

```python
if event.key == pygame.K_UP:
    gator.moving = 5
    # What does 5 mean???
```

Now, open up your `gator.py` file and update the following attributes in the `__init__()` method.

<!-- image pending John's OK: ../static/images/gator.py.png -->

```python
# project_1/gator.py
# --snip-- inside __init__()
        self.rect = self.frames[0].get_rect()

        # Motion Settings
        self.NOT_MOVING = self.settings.GATOR_NOT_MOVING # NEW
        self.UP = self.settings.GATOR_MOVING_UP # NEW
        self.RIGHT = self.settings.GATOR_MOVING_RIGHT # NEW
        self.DOWN = self.settings.GATOR_MOVING_DOWN # NEW
        self.LEFT = self.settings.GATOR_MOVING_LEFT # NEW

        # The `moving` attribute will be the motion variable we
        # use to control the motion of the gator.
        self.moving = self.NOT_MOVING # NEW
# --snip--
```

In the `gator.py` file, there is no need to type `GATOR` in the enums, since these attributes are a part of the gator logic itself. Therefore, we abbreviate them a little. Notice the last line. `self.moving = self.NOT_MOVING`. We are going to make our gator move through this attribute! The `moving` attribute. Each time the gator changes direction or stops moving, we simply update the value of `self.moving` to the appropriate enumerated value and the logic in the gator's `update()` method will take over from there.

Now save the `gator.py` file and then move over to `main.py`.

It is time to update your `_check_key_down_events()`, `_check_key_up_events()`, and `_check_events()` methods.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
# --snip--
    def _check_events(self):
        # Respond to the keyboard and the mouse.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            elif event.type == pygame.KEYDOWN:  # NEW
                self._check_key_down_events(event)  # NEW

            elif event.type == pygame.KEYUP:  # NEW
                self._check_key_up_events(event)  # NEW

    def _check_key_down_events(self, event):
        # Press the 'q' key to quit the game.
        if event.key == pygame.K_q: # NEW
            self.running = False # NEW

        # Directional Controls
        elif event.key == pygame.K_UP: # NEW
            self.gator.moving = self.gator.UP # NEW
        elif event.key == pygame.K_RIGHT: # NEW
            self.gator.moving = self.gator.RIGHT # NEW
        elif event.key == pygame.K_DOWN: # NEW
            self.gator.moving = self.gator.DOWN # NEW
        elif event.key == pygame.K_LEFT: # NEW
            self.gator.moving = self.gator.LEFT # NEW

    def _check_key_up_events(self, event):
        # Control logic for when a key is released.
        pass
# --snip--
```

For now, we do nothing with a "key up event." Let's focus on the "key down event" for now.

The first thing we are looking for here is a `KEYDOWN` event. Notice that the object used in the code is `event.type`. What _type_ of event are we seeing here? 

Next, notice that the actual key presses are logically compared with `event.key`. This object has all the possible key values associated with it that a game player could use. Also notice the capital letter `K` in values like `K_UP`, and `K_DOWN` and so forth. The capital letter `K` is simply a `pygame` abbreviation for the word _key_.

Save all your Python files now at this point.

## The gator update method

Now it is finally time to put the motion logic into the gator's `update()` method. But before we do, we need to mention something important.

We want _nice_, _smooth_ motion. If we just updated the gator's rect object, like it is, then our motion will be _jittery_. Let's go back to the `__init__()` method in the `gator.py` file and add in two very important lines of code.

<!-- image pending John's OK: ../static/images/gator.py.png -->

```python
# project_1/gator.py
# --snip-- inside the __init__() method.
        self.rect = self.frames[0].get_rect()
        self.x = float(self.rect.x) # NEW
        self.y = float(self.rect.y) # NEW

        # Motion Settings
# --snip--
```

By giving the gator `x` and `y` attributes that are floating point numbers, our animation will become smooth and not jittery. Our gator will _flow_ across the screen. :smiley: (A `rect` can only hold whole numbers. Our `x` and `y` can hold numbers like `12.5`, so tiny movements are never lost.)

Ok, now go to the `update()` method in `gator.py` and add in the following code. Remove the `pass` keyword and create the new `update()` method.

```python
# project_1/gator.py
# --snip--
    def update(self):
        if self.moving == self.UP: # NEW
            self.y -= self.settings.gator_up_down_speed # NEW
        elif self.moving == self.DOWN: # NEW
            self.y += self.settings.gator_up_down_speed # NEW
        elif self.moving == self.RIGHT: # NEW
            self.x += self.settings.gator_left_right_speed # NEW
        elif self.moving == self.LEFT: # NEW
            self.x -= self.settings.gator_left_right_speed # NEW

        # The rect object x and y values will automatically
        # be cast back to integers. Pygame will do this for you.
        self.rect.x = self.x # NEW
        self.rect.y = self.y # NEW
# --snip--
```

Now the only thing we need to do is make sure that `gator.update()` runs. How do we do this? By going back into the `update()` method found in `main.py` and typing in the following code. Remove the `pass` keyword.

```python
# project_1/main.py
# --snip--
    def update(self):
        """Controls the updating of screen items, such as coordinates
        and other properties that need to be updated each time a new
        frame is ready to be drawn."""
        self.gator.update() # NEW

    def _draw_items(self):
# --snip--
```

Save all your work, check for typos. If you did everything you were instructed to do, your gator should now move with the appropriate key presses. Give it a try now.

_[Picture coming soon: gator on the move]_
<!-- image pending John's OK: ../static/images/gator_on_the_move.png -->

_So, how cool is this?! I really like seeing results like this. I hope you do too._ 

> [!NOTE]
> **Note:** If in the event the gator is moving way too fast at this point, you can adjust the gator speed settings in the settings.py file.

Ok, let's acknowledge that we still have a problem or two here. First, once our gator starts moving, it will not stop. Do you know why? Go ahead and on your own look back at the `_check_key_up_events()` method found in the `main.py` file and see if you can figure it out on your own.

The second problem is that we do not want our gator to go off screen. We want to keep him visible at all times. Therefore, we will need to set up some boundaries for him.

## Stop Gator! Stop!

If you figured out the stopping problem, it is because there is no code (just `pass`) in our `_check_key_up_events()` method. When you let go of a key, nobody tells the gator to stop! Let's remedy that now.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
# --snip--
    def _check_key_up_events(self, event):
        # Control logic for when a key is released.
        # Replace the `pass` keyword with the lines below.
        if event.key == pygame.K_UP:  # NEW!
            self.gator.moving = self.gator.NOT_MOVING  # NEW!
        elif event.key == pygame.K_DOWN:  # NEW!
            self.gator.moving = self.gator.NOT_MOVING  # NEW!
        elif event.key == pygame.K_RIGHT:  # NEW!
            self.gator.moving = self.gator.NOT_MOVING  # NEW!
        elif event.key == pygame.K_LEFT:  # NEW!
            self.gator.moving = self.gator.NOT_MOVING  # NEW!

        # Hmm. I wonder if there is a way to make the code
        # block above a little shorter?
# --snip--
```

Save and run your file and you will see that your gator stops once you release the appropriate key.

## We all need boundaries

Now it is time to give our little gator some boundaries. First, we don't want him to go anywhere off the screen. That is pretty standard. Are there any other types of boundaries that we want to establish? Well for this game, yes, there are!

You see, in this game, our gator will only be able to move to the half way point across the screen. The enemies will begin on the right-hand side and so our hero will have a limited range. 

Secondly, we are going to have a scoreboard at the top of the screen, and maybe a little panel with information at the bottom. Here is a quick preview of where we are going.

_[Picture coming soon: A Quick Preview]_
<!-- image pending John's OK: ../static/images/chp_010_a_preview_of_things_to_come.png -->

_This is where we are going. An army of evil gators on the right, a scoreboard above and little sub panel below that is hidden. It looks like the water. Even cute little gator icons that represent the number of remaining lives._

I really had a lot of fun with this little game. We are still in development right now in this lesson, but if you stay with me, things are going to get even more intense and motivating along the way. :smile:

## Creating guides

A good game developer also develops their own tools to help them make a great game. That is what we are going to do right now. We are going to give our game the ability to draw some guides (lines) that show the boundaries where our little gator will be allowed to travel. Let's start the process now.

_[Picture coming soon: Creating Guides]_
<!-- image pending John's OK: ../static/images/chp_010_the_guides_in_place.png -->

Now the decision I have made is to provide for you two files that I made to make this work. Make sure you have the two Python files placed into your root project folder.

1. game_tool_settings.py
2. guide.py

You can find these files at the following links: [game_tool_settings.py](../project%201/end_of_lesson_two_results/game_tool_settings.py) and [guide.py](../project%201/end_of_lesson_two_results/guide.py). Click a file, then click the **Download raw file** button (the arrow pointing down). Or, create the two files yourself and type in the code below.

```python
# project_1/game_tool_settings.py
# The code block below is all NEW!
import pygame

class GameToolSettings:
    def __init__(self, game_instance):
        self.screen_width = game_instance.settings.screen_width
        self.screen_height = game_instance.settings.screen_height

        # Guideline Settings
        self.guide_color = (255, 255, 153)  # nice bright yellow.
        self.line_width = 1

        # Boundary settings
        self.left_boundary = 10
        self.lb_begin = (self.left_boundary, 0)
        self.lb_end = (self.left_boundary, self.screen_height)

        self.bottom_boundary = 20
        self.bb_begin = (0, self.screen_height - self.bottom_boundary)
        self.bb_end = (self.screen_width, self.screen_height - self.bottom_boundary)

        self.top_boundary = 20
        self.tb_begin = (0, self.top_boundary)
        self.tb_end = (self.screen_width, self.top_boundary)

        self.middle_boundary = self.screen_width // 2
        self.mb_begin = (self.middle_boundary, 0)
        self.mb_end = (self.middle_boundary, self.screen_height)

        self.boundary_guides = [
            (self.tb_begin, self.tb_end),
            (self.bb_begin, self.bb_end),
            (self.lb_begin, self.lb_end),
            (self.mb_begin, self.mb_end),
        ]
```

```python
# project_1/guide.py
# All the code in the block below is NEW! 

import pygame

from pygame.sprite import Sprite

class Guide(Sprite):

    def __init__(self):
        super().__init__()
        self._begin = None
        self._end = None
        self._color = None
        self._line_width = None

    def update(self):
        pass

    def blitme(self, surface):
        pygame.draw.line(surface, self._color, self._begin, self._end, self._line_width)

    def __str__(self):
        return f"{self._begin}:{self._end}, color:{self._color}"
```

Once you have these files in your project's root folder, let's add in the following lines of code into our `main.py` file to get this working. Here are the new items you need to import and update.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
# At the top of the file add in the following import statements.
import sys, pygame

from pygame.sprite import Group # NEW
from settings import Settings
from game_tool_settings import GameToolSettings # NEW
from guide import Guide # NEW
from gator import Gator
# --snip--
```

Next, we add the following lines into the `__init__()` method to our `Game` class.

```python
# project_1/main.py
# --snip-- inside __init__()
        # Create the hero
        self.gator = Gator(self)

        # Create the game tool settings instance
        self.tool_settings = GameToolSettings(self) # NEW

        # ---- Game Tools ----
        self.guides = Group() # NEW
        for point in self.tool_settings.boundary_guides: # NEW
            guide = Guide() # NEW
            guide._color = self.tool_settings.guide_color # NEW
            guide._line_width = self.tool_settings.line_width # NEW
            guide._begin = point[0] # NEW
            guide._end = point[1] # NEW
            self.guides.add(guide) # NEW

        # Game clock
        self.clock = pygame.time.Clock()
# --snip--
```

Finally add in the following lines in the `_draw_items()` method in the `main.py` file to make the guides draw themselves.

```python
# project_1/main.py
# --snip--
    def _draw_items(self):
        self.surface.fill(self.settings.bg_color)
        self.gator.blitme()

        for guide in self.guides: # NEW
            guide.blitme(self.surface) # NEW

        self.screen.blit(
            pygame.transform.scale(self.surface, self.settings.scale_size),
            (0, 0),
        )
        pygame.display.flip()
# --snip--
```

Save all your files and then run the program. You should now see the guides drawn to the screen.

Finally, before we move back into developing our game, let's give ourselves the ability to toggle the guidelines on or off by pressing a button.

```python
# project_1/main.py
# --snip-- inside the __init__() method.
        # ---- Game Tools ----
        self.toggle_guides = False # NEW
        self.guides = Group()
        for point in self.tool_settings.boundary_guides:
# --snip--
```

```python
# project_1/main.py
# --snip-- inside the _check_key_down_events() method.
        elif event.key == pygame.K_LEFT:
            self.gator.moving = self.gator.LEFT

        # Toggle the Guidelines
        elif event.key == pygame.K_1: # NEW
            self.toggle_guides = not self.toggle_guides # NEW
# --snip--
```

Finally, update the drawing of the guides in the `_draw_items()` method. Make sure your indentation is correct.

```python
# project_1/main.py
# --snip-- inside the _draw_items() method.
        if self.toggle_guides: # NEW
            for guide in self.guides: # NEW INDENTATION
                guide.blitme(self.surface) # NEW INDENTATION
# --snip--
```

Now, when you activate the game, you can _toggle_ the guidelines on and off by pressing the `1` key on the keyboard. Ok, back to boundaries.

## Back to boundaries

The logic is quite simple really. We are going to make the following comparisons.

* If the x value of the gator's rectangle is less than the left boundary, stop moving.
* If the y value of the gator's rectangle is less than the upper boundary, stop moving.
* If the x + gator_width value is more than the middle boundary, stop moving.
* If the y + gator_height value is more than the bottom boundary, stop moving.

Let's add this logic into the gator's `update()` method. But first, our gator needs to know his own width and height. Save all your files, then return to `gator.py` and add these two attributes into the `__init__()` method.

```python
# project_1/gator.py
# --snip-- inside __init__()
        self.rect = self.frames[0].get_rect()
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        self.width = float(self.rect.width) # NEW!
        self.height = float(self.rect.height) # NEW!
# --snip--
```

Now go to its `update()` method.

```python
# project_1/gator.py
# --snip-- in the update() method
        elif self.moving == self.LEFT:
            self.x -= self.settings.gator_left_right_speed

        # boundary checker (left and right)
        if self.x < self.settings.left_boundary: # NEW !
            self.x = self.settings.left_boundary # NEW !
        elif self.x + self.width > self.settings.middle_boundary: # NEW !
            self.x = self.settings.middle_boundary - self.width # NEW !

        # boundary checker (top and bottom)
        if self.y < self.settings.top_boundary: # NEW !
            self.y = self.settings.top_boundary # NEW !
        elif self.y + self.height > self.settings.bottom_boundary: # NEW !
            self.y = self.settings.bottom_boundary - self.height # NEW !

        self.rect.x = self.x
        self.rect.y = self.y
# --snip--
```

Notice that we use **two** `if` statements, one for left and right, and one for top and bottom. If we chained all four checks together with `elif`, then a gator that is too far left _and_ too far up at the same time would only get fixed in one direction.

Our little hero should now be limited to the left hand portion of the stage. Save all your files and try the game.

_[Picture coming soon: Gator Bounded]_
<!-- image pending John's OK: ../static/images/gator_bounded.png -->

## Center the gator

There is one more method we should add to our Gator class. The ability to center our gator on the screen within his field of play. We really won't make use of this method until the very end, but it is a good idea to implement it now.

Open the `gator.py` file and add in the `center_gator()` method. Make sure it has the same indentation level as all the other class methods.

```python
# project_1/gator.py
# The method is all NEW !
    def center_gator(self):
        self.x = float(self.settings.left_boundary)
        self.y = float((self.surface.get_height() - self.height) / 2)
        self.rect.x = self.x
        self.rect.y = self.y
```

Now return to the `__init__()` method in the `main.py` file and add in the following line.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
# --snip-- inside the __init__() method.
        self.gator = Gator(self)
        # This will guarantee that our little hero is centered in his playing field.
        self.gator.center_gator() # NEW
```

## Lesson Checkpoint

Before you move on to Lesson 3, make sure **all** of these work:

- [ ] The arrow keys move the gator, and he stops when you let go of the key.
- [ ] The gator cannot leave the left half of the screen, cannot go up into the top panel area, and cannot go below the bottom guide line.
- [ ] The gator starts on the left side, halfway down the screen.
- [ ] Pressing `1` turns the yellow guide lines on and off.
- [ ] Pressing `q` closes the game.

Your project should now look like this:

<pre class="console">
project_1/
├── game_tool_settings.py
├── gator.py
├── guide.py
├── main.py
├── settings.py
└── images/
    ├── enemy_gator.png
    ├── fireball.png
    └── gator.png
</pre>

You can compare your files with ours in the [end of lesson two results](../project%201/end_of_lesson_two_results/) folder. (Ours does not have the `q` key or `center_gator()` yet. Yours should.)

## Common Mistakes

> [!WARNING]
> **Common Mistakes (and how to fix them)**
>
> * **`SyntaxError: expected ':'`.** A `def`, `if`, `elif`, or `for` line is missing its colon at the end, for example `def update(self)`.
> * **The gator moves forever after you let go of a key.** `_check_key_up_events()` still just says `pass`, or the `KEYUP` branch is missing from `_check_events()`.
> * **The gator does not move at all.** `self.gator.update()` is missing from the game's `update()` method, or you are checking `self.gator.moving == ...` with a typo in `UP`, `DOWN`, `LEFT`, or `RIGHT`.
> * **`AttributeError: 'Gator' object has no attribute 'width'`.** Add `self.width` and `self.height` to the gator's `__init__()` method.
> * **`ModuleNotFoundError: No module named 'guide'` (or `game_tool_settings`).** The two tool files must sit right inside `project_1`, next to `main.py`, not inside `images`.
> * **`NameError: name 'Group' is not defined`.** Add `from pygame.sprite import Group` to the top of `main.py`.
> * **The guides never show up.** Press `1`. They start turned off. Also check that `guide.blitme(self.surface)` is indented _inside_ the `for` loop.
> * **`AttributeError: 'Gator' object has no attribute 'center_gator'`.** The `center_gator()` method is not lined up with the other methods in the `Gator` class (it is indented too far, or not far enough).

## Beyond Python

Pixel Art is still alive and well today! Even though computer graphics have advanced into hyper-realism, there is still something almost timeless and endearing about playing a game in that traditional blocky form that dates back to the years when technology was much more limited and developers had to get extremely creative to tell their stories and make their games.

There are LOADS of places online where you can create your own pixel art for free, and go through tutorials with experienced instructors who still make a living by making pixel sprites come to life.

If you are interested, go ahead and give [https://www.piskelapp.com/](https://www.piskelapp.com/) a try.

## Challenge

**Challenge 1:** _Thinking Ahead_.. Now that you know a little bit about drawing the gator to the screen, how would you go about making the gator increase in size if he gets a power_up? Shrink in size if he gets hit? See if you can write out a plan to accomplish this idea. [Do not do any serious alterations to your code however. If you want to try and implement these ideas, I suggest you make a complete copy of what you have at this point.]

**Challenge 2:** What if our gator hero had a partner that rode on his back? Do some research about pixel art online and think up an idea for creating a friend for our reptilian protagonist.

**Challenge 3:** How many stages do you think this game should have until you meet the final boss? We'll get into creating our enemy fleet in a later lesson.

## Summary

_Do not move on to the next lesson until you have all items up and working correctly from this lesson and the one prior to it._

In this lesson we learned the following topics...

1. How to move our gator hero using the keyboard.
2. How to check events using pygame
3. Creating and Editing an update() method for our gator.
4. Add boundaries for our hero.
5. Creating tools for our game.

**Projected Lesson Read Time: Relative to each learner.**

&#169; 2025 LogosTeach - All Rights Reserved
