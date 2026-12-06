---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-12-06
chapter_number: 10
lesson_number: 3
lesson_title: Great Balls of Fire!
---

# Great Balls Of Fire!

> [!NOTE]
> **Note:** Make sure to try each of these code snippets below on your own. Don't just read. Do! You will learn more from typing the code and making mistakes along the way than you will from just reading.

> [!IMPORTANT]
> **Updated Lesson (December 2026).** This online version of the lesson replaces the printed textbook version. Every step was re-tested with **Python 3.13** and **pygame-ce 2.5** (2.5.8), the Community Edition of Pygame. If the textbook and this page disagree, follow this page.

## Lesson Outline

- [Great Balls Of Fire!](#great-balls-of-fire)
  - [Lesson Outline](#lesson-outline)
  - [Introduction](#introduction)
  - [The fireball class](#the-fireball-class)
  - [Loading fire frame by frame](#loading-fire-frame-by-frame)
  - [Completing the initialize method](#completing-the-initialize-method)
  - [Getting an image](#getting-an-image)
  - [Set the rectangle location](#set-the-rectangle-location)
  - [Updating our fireball](#updating-our-fireball)
  - [Blit me](#blit-me)
  - [StopWatch](#stopwatch)
  - [Plugging fireball and stopwatch into main](#plugging-fireball-and-stopwatch-into-main)
  - [Mouthy gator timers](#mouthy-gator-timers)
  - [Learning to change animation frames](#learning-to-change-animation-frames)
  - [Lesson Checkpoint](#lesson-checkpoint)
  - [Common Mistakes](#common-mistakes)
  - [Beyond Python](#beyond-python)
  - [Challenge](#challenge)
  - [Summary](#summary)

## Introduction

Psalm 27:14 (NKJV) - "Wait on the LORD; Be of good courage, And He shall strengthen your heart; Wait, I say, on the LORD!"

I don't know about you, but sometimes an idea gets me so excited that I get in my own way. In other words, I lose patience, and try to accomplish something too quickly at the expense of quality. Never a good thing.

Waiting upon the LORD is always a good thing. Even when we don't want to. Waiting on the LORD takes courage. The Hebrew concept of _heart_ encompassed more than just the emotional life. It also involved the mind and thought life as well. This means that when we wait upon the LORD, not only are we to quiet ourselves before Him, but we are also to prepare our minds with meditative thoughts of Him that will make us courageous. Take courage dear one! The waiting is worth it if we wait the way He wants us to. :smiley:

In this lesson, we are going to get the fireball mechanism working. The plan is that when the user hits the space bar on their keyboard, our hero opens his mouth and a fireball comes out and flies across the screen in the rightward direction. Let's get going!

## The fireball class

Create an empty Python file named `fireball.py`. Let's begin with the first part of our `__init__()` method. There is a lot of ground to cover here. Again, I've tried to explain as much as possible in the comments in the code block below, so please read through these.

<!-- image pending John's OK: ../static/images/fireball.py.png -->

```python
# project_1/fireball.py
# The code block below is all NEW!

import os
import pygame

from pygame.sprite import Sprite

# We are going to create this class soon.
from stopwatch import StopWatch

class Fireball(Sprite):
    # A representation of a fireball.

    def __init__(self, game_instance):
        # Initialize the fireball resources

        # Since Fireball is an instance of Sprite, we need a call
        # to super()
        super().__init__()
        self.settings = game_instance.settings
        self.surface = game_instance.surface

        # load all 8 fireball images located in one image file.
        self.sheet = pygame.image.load(os.path.join("images", "fireball.png"))

        # will create the stopwatch class shortly after we finish fireball.
        # I found that my animations were drawing too quickly.
        self.animation_stop_watch = StopWatch(
            self.settings.fire_ball_animation_interval
        )

        # For now, make the scale normal.
        self.scale = 1

        # current frame is frame 0
        self.current_frame = 0

        # 8 frames of fireball magic being loaded from the sheet.
        # we will use this list to advance through our fireball animation.
        self.key_frames = [0, 1, 2, 3, 4, 5, 6, 7]
```

> [!NOTE]
> **Note**: Please make sure to read the comments in any code block given. I will continue to try to use the comments as a means of explaining the code itself.

Notice that in this code we use a `StopWatch()` class. We have not created this class yet, but we will. I found on my machine that my animations were too fast, so I created a stopwatch object that helps me manage my animations. It's customizable, and we will use it again for our gator's mouth. Ok, once you understand the code block above, add the next part to the `__init__()` method.

## Loading fire frame by frame

```python
# project_1/fireball.py
# --snip-- continuing with the Fireball __init__() method.
        # ALL OF THE CODE BELOW IS NEW!
        """ The frames attribute will contain the images of the fireball
        animations loaded from the fireball spritesheet."""
        self.frames = [
            self.get_image(
                0, # column number
                0, # row number
                self.settings.fire_ball_width,
                self.settings.fire_ball_height,
                self.scale,
                self.settings.alpha_color,
            ),
            self.get_image(
                1, # column number
                0, # row number
                self.settings.fire_ball_width,
                self.settings.fire_ball_height,
                self.scale,
                self.settings.alpha_color,
            ),
            self.get_image(
                0, # column number
                1, # row number
                self.settings.fire_ball_width,
                self.settings.fire_ball_height,
                self.scale,
                self.settings.alpha_color,
            ),
            self.get_image(
                1, # column number
                1, # row number
                self.settings.fire_ball_width,
                self.settings.fire_ball_height,
                self.scale,
                self.settings.alpha_color,
            ),
            self.get_image(
                0, # column number
                2, # row number
                self.settings.fire_ball_width,
                self.settings.fire_ball_height,
                self.scale,
                self.settings.alpha_color,
            ),
            self.get_image(
                1, # column number
                2, # row number
                self.settings.fire_ball_width,
                self.settings.fire_ball_height,
                self.scale,
                self.settings.alpha_color,
            ),
            self.get_image(
                0, # column number
                3, # row number
                self.settings.fire_ball_width,
                self.settings.fire_ball_height,
                self.scale,
                self.settings.alpha_color,
            ),
            self.get_image(
                1, # column number
                3, # row number
                self.settings.fire_ball_width,
                self.settings.fire_ball_height,
                self.scale,
                self.settings.alpha_color,
            ),
        ]
```

Ok, so what is going on here? We are loading each frame of animation individually here from the `fireball.png` file. This image file is broken up into two columns and four rows. Remember that many times in this course, counting begins with zero. No change here either. We have column 0, and column 1, and we have rows 0, 1, 2, and 3. The image below shows the location of each frame of animation from the `fireball.png` file.

_[Picture coming soon: Understanding Fireball.png]_
<!-- image pending John's OK: ../static/images/understanding_fireball.png -->

In case you were wondering from the code block above, an _alpha color_ is a color chosen for the express purpose of not drawing it. That is right! We ignore the alpha color. This helps with transparency effects.

## Completing the initialize method

Let's finish off the `__init__()` method.

```python
# project_1/fireball.py
# --snip-- still inside __init__()
        # The size of the fireball hit rectangle will be the same size
        # as the rectangle of the first frame.
        self.rect = self.frames[0].get_rect() # NEW
        self.x = float(self.rect.x) # NEW
        self.y = float(self.rect.y) # NEW
        self.width = self.rect.width # NEW
        self.height = self.rect.height # NEW

        # Fireballs need a way to be removed from memory and this
        # is how we will accomplish this.
        self.remove_from_screen = False # NEW

        # Get that animation timer going!
        self.animation_stop_watch.start_timer() # NEW
```

Alright! That completes the `__init__()` method for our `Fireball` class.

## Getting an image

This next function is pure magic. It will allow us to load our images from our sprite-sheets. Ok, it's not magic, but it is amazing!

```python
# project_1/fireball.py
# The code block below is all NEW!

    def get_image(self, col_x, row_y, width, height, scale, color):
        image = pygame.Surface((width, height)).convert_alpha()
        image.blit(
            self.sheet, (0, 0), ((col_x * width), (row_y * height), width, height)
        )

        # if we want the image larger or smaller, this is where that
        # happens.
        image = pygame.transform.scale(image, (width * scale, height * scale))
        image.set_colorkey(color)

        return image
```

_blit_ is an old fashioned computer animation term. Animation in a video game basically boils down to copying data from one memory location to another. In our case, from our hard drive and into the memory blocks on your graphics card. This process is known as _blitting_.

## Set the rectangle location

Sometimes we will need to update the location of our fireball rectangle. It will be flying across the screen of course.

```python
# project_1/fireball.py
# The code block below is all NEW!
    def set_rect_location(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.rect.x = self.x
        self.rect.y = self.y
```

## Updating our fireball

Our update method will handle the updating of the fireball coordinates, the animation stopwatch, and signalling when a fireball should be removed from the screen.

```python
# project_1/fireball.py
# The code block below is all NEW!

    def update(self):
        self.x += self.settings.fire_ball_speed
        self.rect.x = self.x
        self.animation_stop_watch.tick()

        # alarm trips when enough time has passed to signal
        # advancing to the next frame.
        if self.animation_stop_watch.trip_alarm():
            self.current_frame += 1
            self.animation_stop_watch.reset()
            self.animation_stop_watch.start_timer()

        # We only have 8 frames, when we reach the end
        # it is time to return to the beginning of the
        # frame list.
        if self.current_frame % len(self.key_frames) == 0:
            self.current_frame = 0

        # Fireball is OFF the screen! Signal for removal.
        if self.rect.x > self.settings.screen_width:
            self.remove_from_screen = True
```

## Blit me

Lastly, every object on the screen should have the ability to draw / blit itself!

```python
# project_1/fireball.py
# The code block below is all NEW!
    def blitme(self):
        self.surface.blit(self.frames[self.key_frames[self.current_frame]], self.rect)
```

And that is the Fireball class! Ok, time to move on to StopWatch.

## StopWatch

The purpose of our `StopWatch` class is to add a mechanism into our game where we can slow down certain animations that may be drawn to the screen too quickly. Another way of putting it, is that it will allow us to have longer animation intervals with fewer frames.

Class `StopWatch` is a little bit shorter than `Fireball`. Its functionality is based upon the `time` module built into the Python standard library. 

For our purposes, a _time interval_ will be the elapsed time the processor takes between drawing the last frame and drawing the current one. Once the current time has passed this interval, we signal that it is time to move on to the next frame of animation.

The behaviors of `StopWatch` are simple. 

* set the timer
* reset the timer
* set a new interval
* get elapsed time
* tick
* trip alarm

Here is the code.

<!-- image pending John's OK: ../static/images/stopwatch.py.png -->

```python
# project_1/stopwatch.py
# The code block below is all NEW!

import time

class StopWatch:
    def __init__(self, time_interval=0.0):
        self.interval = time_interval
        self.start = 0.0
        self.end = 0.0
        self.elapsed_time = 0.0
        self.ticking = False
        self.alarm = False

    def reset(self):
        self.start = 0.0
        self.end = 0.0
        self.ticking = False
        self.alarm = False
        self.elapsed_time = 0.0

    def set_interval(self, new_interval):
        self.interval = new_interval

    def start_timer(self):
        self.reset()
        if self.ticking == False:
            self.ticking = True
            self.start = time.time()

    def get_elapsed_time(self):
        return self.elapsed_time

    def tick(self):
        if self.ticking:
            # get the current time-stamp
            self.end = time.time()
            # calculate the elapsed time difference
            self.elapsed_time += self.end - self.start
            # the starting position is now set to the ending position.
            self.start = self.end

        # Run this each time, but it will only sound off
        # when elapsed time is larger than the time interval.
        self.trip_alarm()

    def trip_alarm(self):
        if self.elapsed_time > self.interval:
            self.ticking = False
            # Yes! The alarm has tripped!
            self.alarm = True

        return self.alarm
```

## Plugging fireball and stopwatch into main

Now, we turn our attention back to our `main.py` file. That is, our main game code.

You will need to add in a new import statement at the top of the file.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
import sys, pygame

from pygame.sprite import Group
from settings import Settings
from game_tool_settings import GameToolSettings
from guide import Guide
from gator import Gator
from fireball import Fireball # NEW!
# --snip--
```

Now, in the `main.py` `__init__()` method, perhaps after you create your `gator` attribute, add in the following fireball attributes.

```python
# project_1/main.py
# --snip-- inside the __init__() method
        # Create the hero
        self.gator = Gator(self)
        self.gator.center_gator()

        # Fireball attributes
        self.number_of_fireballs = 0 # NEW
        self.fireballs = pygame.sprite.Group() # NEW
# --snip--
```

Ok, so now we are done with the `__init__()` method. Let's create a method that will remove off screen fireballs. Add this in as a new method/behavior somewhere in your game class. _perhaps after `update()`_

```python
# project_1/main.py
# NEW METHOD! All items NEW!
    def remove_off_screen_fireballs(self):
        for fireball in self.fireballs.copy():
            if fireball.remove_from_screen:
                self.fireballs.remove(fireball)
                self.number_of_fireballs -= 1
                self.number_of_fireballs = max(0, self.number_of_fireballs)
```

Now, we need a way to actually shoot a fireball. The coordinates here have been chosen carefully so that when our hero shoots a fireball it appears roughly in the correct place when it is launched across the screen. Just in front of our gator's mouth.

```python
# project_1/main.py
# NEW METHOD! All items NEW!
    def shoot_fire_ball(self):
        # pressing the space bar makes your gator shoot
        # a fireball
        if self.number_of_fireballs < self.settings.max_fire_balls:
            fire_ball = Fireball(self)

            # alignment of fireball with your gator
            fire_ball.x = self.gator.x + self.gator.width
            fire_ball.y = self.gator.y + (
                self.gator.height // 2 - fire_ball.height // 2
            )
            fire_ball.rect.x = fire_ball.x
            fire_ball.rect.y = fire_ball.y
            self.fireballs.add(fire_ball)
            self.number_of_fireballs += 1
```

Next, add in the following line to your game's `update` method.

```python
# project_1/main.py
# --snip--
    def update(self):
        """Controls the updating of screen items, such as coordinates
        and other properties that need to be updated each time a new
        frame is ready to be drawn."""
        self.gator.update()
        self.fireballs.update() # NEW
```

Next, when we hit the spacebar we want our gator to shoot a fireball. Find your `_check_key_down_events()` method and then in the KEYDOWN section add in the following line of code.

```python
# project_1/main.py
# --snip-- inside _check_key_down_events()
        elif event.key == pygame.K_LEFT:
            self.gator.moving = self.gator.LEFT

        # Shooting fireballs
        elif event.key == pygame.K_SPACE and not self.pause: # NEW
            self.shoot_fire_ball() # NEW

        # Toggle the Guidelines
        elif event.key == pygame.K_1:
            self.toggle_guides = not self.toggle_guides
# --snip--
```

Save :floppy_disk:  all your files and run the `main.py` file. You should be allowed to fire up to 5 fireballs and then.. nothing. Next, let's remove fireballs from memory once they exit the screen.

Go into your `_check_events()` method and add in the following block of code.

```python
# project_1/main.py
# --snip--
    def _check_events(self):
        # Respond to the keyboard and the mouse.
        for event in pygame.event.get():
            # --snip--
            elif event.type == pygame.KEYUP:
                self._check_key_up_events(event)

        # check these events only if the game is
        # not paused.
        # Make sure this code block is OUTSIDE the for loop above.
        if not self.pause: # NEW
            self.remove_off_screen_fireballs() # NEW
```

Finally, we need to draw the fireballs that we shoot to the screen. Go to the `main.py` `_draw_items()` method and create the following new lines of code.

```python
# project_1/main.py
# --snip--
    def _draw_items(self):
        self.surface.fill(self.settings.bg_color)
        self.gator.blitme()

        if self.number_of_fireballs > 0: # NEW
            for fireball in self.fireballs: # NEW
                fireball.blitme() # NEW

        if self.toggle_guides:
            for guide in self.guides:
                guide.blitme(self.surface)

        self.screen.blit(
            pygame.transform.scale(self.surface, self.settings.scale_size),
            (0, 0)
        )

        pygame.display.flip()
```

Save :floppy_disk:  and run the code and now you should be able to fire as many fireballs as you want. At least it will look that way.

Ok, now we want our gator to open its mouth when we shoot a fireball, and we don't want to be able to shoot a fireball until the gator closes its mouth. How do we accomplish this?

The first thing we do is we add two attributes. First, a boolean value which tells us if the gator's mouth is open or not, and second a stopwatch instance that times the interval for how long the mouth should be open. Then we add logic that says, _"don't allow another fireball until the gator closes its mouth."_

Save :floppy_disk:  all your work and then go into the `gator.py` file.

## Mouthy gator timers

Add in the following import in `gator.py`.

<!-- image pending John's OK: ../static/images/gator.py.png -->

```python
# project_1/gator.py
import os, pygame
from pygame.sprite import Sprite
from stopwatch import StopWatch # NEW
```

Next, add in the following attributes in the gator's `__init__()` method. Best to place them at the end of the method.

```python
# project_1/gator.py
# --snip-- at the end of __init__()
        self.moving = self.NOT_MOVING

        # Mouth attributes
        self.mouth_open = False # NEW
        self.mouth_watch = StopWatch(self.settings.mouth_open_interval) # NEW

        self.current_frame = 0 # NEW
```

## Learning to change animation frames

Now go all the way down to the gator `blitme()` method and change the number 0 in the line to read `self.current_frame`.

```python
# project_1/gator.py
# --snip-- inside blitme()
        # Replace the old blit line with this new one.
        self.surface.blit(self.frames[self.current_frame], self.rect) # NEW!
```

Now, when the `current_frame = 0` then the gator's mouth is closed, but when `current_frame = 1` then the gator's mouth is open. 

_Left To The Student_: Having 0 and 1 in the code like this introduced some _magic numbers_. It is a good idea to avoid magic numbers in your code as much as possible. Can you create your own settings in the `settings.py` file and then use these in your gator code to replace the 0 and the 1 for the `current_frame` attribute? Make sure to name these settings in such a way that they are clear, yet the naming is not too long. I recommend using the word `INDEX` in the setting name.

Now it's time to update the gator's `update()` method. Add in the following lines.

```python
# project_1/gator.py
# --snip--
    def update(self):
        self.mouth_watch.tick() # NEW
        if self.mouth_watch.ticking: # NEW
            self.current_frame = 1 # NEW
            self.mouth_open = True # NEW
        else: # NEW
            self.current_frame = 0 # NEW
            self.mouth_watch.reset() # NEW
            self.mouth_open = False # NEW

        if self.moving == self.UP:
            self.y -= self.settings.gator_up_down_speed
# --snip--
```

Ok, now for the timing logic. Save :floppy_disk:  your work and return to the `main.py` file.

Go to the `_check_key_down_events()` method and alter the code in the section where the user hits the space bar.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
# --snip-- inside _check_key_down_events()
        elif event.key == pygame.K_SPACE and not self.pause:
            if not self.gator.mouth_open: # NEW!
                self.gator.mouth_watch.start_timer() # NEW
                self.shoot_fire_ball()
```

Save :floppy_disk:  all your work and run the code. You now have a fire breathing gator. Congratulations. I am proud of you!

## Lesson Checkpoint

Before you move on to Lesson 4, make sure **all** of these work:

- [ ] Pressing the space bar shoots a flickering fireball out of the gator's mouth, and it flies to the right.
- [ ] The gator's mouth opens for a moment each time he shoots, then closes.
- [ ] Holding down or tapping the space bar quickly does not create a solid stream of fire. You must wait for the mouth to close.
- [ ] After fireballs leave the screen, you can keep shooting (they are being removed).
- [ ] Everything from Lessons 1 and 2 still works (moving, boundaries, `1` for guides, `q` to quit).

Your project should now look like this:

<pre class="console">
project_1/
├── fireball.py
├── game_tool_settings.py
├── gator.py
├── guide.py
├── main.py
├── settings.py
├── stopwatch.py
└── images/
    ├── enemy_gator.png
    ├── fireball.png
    └── gator.png
</pre>

You can compare your files with ours in the [end of lesson three results](../project%201/end_of_lesson_three_results/) folder.

## Common Mistakes

> [!WARNING]
> **Common Mistakes (and how to fix them)**
>
> * **`ModuleNotFoundError: No module named 'stopwatch'`.** Create `stopwatch.py` right inside `project_1`. The file name is all lowercase; the class inside is `StopWatch`.
> * **`AttributeError: 'Fireball' object has no attribute 'get_image'`** (or `'blitme'`). Those methods are indented too far (inside `__init__()`) or not far enough (outside the class). Every `def` in the class lines up 4 spaces in.
> * **`NameError: name 'Fireball' is not defined`.** Add `from fireball import Fireball` to the top of `main.py`.
> * **Only 5 fireballs ever come out.** `remove_off_screen_fireballs()` is not being called, or it is inside the `for event in ...` loop instead of after it.
> * **Fireballs appear but do not move.** `self.fireballs.update()` is missing from the game's `update()` method.
> * **`IndexError: list index out of range` in `fireball.py`.** Check that `self.key_frames` has 8 numbers (0 through 7) and that `self.frames` has 8 `get_image()` calls.
> * **The fireball does not flicker.** Check the column and row numbers in the 8 `get_image()` calls, and that `tick()` is called in `update()`.
> * **The gator's mouth never opens.** `self.gator.mouth_watch.start_timer()` is missing from the space bar code, or `blitme()` still draws `self.frames[0]` instead of `self.frames[self.current_frame]`.

## Beyond Python

If you want to begin modelling things in the real world, you will need to learn some physics. One aspect of physics is called _Newtonian mechanics_. Newtonian mechanics is based upon Sir Isaac Newton's three laws of motion.

1. Inertia. If no force acts upon a body, its velocity shall not change.
2. Force, Mass, and Acceleration. The force acting upon an object is equal to the mass of that object times its acceleration.
3. Action and Reaction. For every action there is an equal and opposite reaction. Did you know that as you push down on the ground with your weight, the ground pushes back up on you with that same amount of force? Otherwise you would either fall through the ground or constantly be lifted up into the air.

Think of a 2D game you might like to create, and for your main protagonist, think of how you want them to interact with the world. How do they jump, if they even do jump? Do they encounter other objects on the screen? Does velocity play a role in your game's physics? How about other attributes like acceleration, mass, force, direction, etc? 

## Challenge

**Challenge 1:** Can you make it so that when the gator shoots a fireball, the motion of the fireball has a _wave_ pattern. Not too much mind you! Just a slight, up and down motion to it.

**Challenge 2:** Can you alter the code so that every 5th fireball is twice the size as the previous fireballs? **Warning!** If you do this you will also have to account for the size of the fireballs `rect` width and heights as well.

**Challenge 3:** Can you slow down or speed up the velocity of the fireballs?

## Summary

Do not move on to the next lesson until you have all your code working from this lesson and the prior lessons!

In this lesson we learned how to..

1. Control animations with a timer object.
2. Load images from a sprite-sheet using column and row numbers.
3. Remove objects that visually go off screen.

**Projected Lesson Read Time: Relative to each student**

&#169; 2025 LogosTeach - All Rights Reserved
