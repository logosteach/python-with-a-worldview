---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-12-06
chapter_number: 10
lesson_number: 5
lesson_title: Loading the Fleet
---

# Loading the Fleet

> [!NOTE]
> **Note:** Make sure to try each of these code snippets below on your own. Don't just read. Do! You will learn more from typing the code and making mistakes along the way than you will from just reading.

> [!IMPORTANT]
> **Updated Lesson (December 2026).** This online version of the lesson replaces the printed textbook version. Every step was re-tested with **Python 3.13** and **pygame-ce 2.5** (2.5.8), the Community Edition of Pygame. If the textbook and this page disagree, follow this page.

## Lesson Outline

- [Loading the Fleet](#loading-the-fleet)
  - [Lesson Outline](#lesson-outline)
  - [Introduction](#introduction)
  - [Initializing the enemy instance](#initializing-the-enemy-instance)
  - [Re-implementation of get image](#re-implementation-of-get-image)
  - [Implementing the load frames method](#implementing-the-load-frames-method)
  - [Back to our initialization method](#back-to-our-initialization-method)
  - [Create just one enemy for now](#create-just-one-enemy-for-now)
  - [Check if the level code is working](#check-if-the-level-code-is-working)
  - [Create the enemy fleet](#create-the-enemy-fleet)
  - [Lesson Checkpoint](#lesson-checkpoint)
  - [Common Mistakes](#common-mistakes)
  - [Beyond Python](#beyond-python)
    - [The Good Ole - Cathode Ray Tube](#the-good-ole---cathode-ray-tube)
  - [Challenge](#challenge)
  - [Summary](#summary)

## Introduction

Daniel 4:36 (NKJV) - "At the same time my reason returned to me, and for the glory of my kingdom, my honor and splendor returned to me. My counselors and nobles resorted to me, I was restored to my kingdom, and excellent majesty was added to me."

God is in control. End of case. Nebuchadnezzar's reason did not return until the LORD said it was time. 

In like manner, our enemy gators will have no behavior until we program it there. Now, we are not God, so any behavior or reasoning we give them is extremely limited. We are doing this to make a game, God gives reasoning to bless others for relationship with Him and to bring Himself glory. _Rev 4:11_

> [!NOTE]
> **Note:** Some of the lines of code in this lesson are _loooooong._ This means that that line will break to a new line. This is only because the code is being printed out into a document of limited width. In your code editor, for those lines that break, it will be preferable if you type the long lines in a single line.

## Initializing the enemy instance

Let's now begin to add in attributes into our `Enemy` class via the `__init__()` method. Replace the `pass` keyword with the new content below into the `__init__()` method. I have added explanations in the comments in the code block below to help you.

<!-- image pending John's OK: ../static/images/enemy.py.png -->

```python
# project_1/enemy.py
# --snip--
    # This is a NEW block of code for __init__()
    # Replace the `pass` keyword with everything below.

    def __init__(self, game_instance, gator_level=None):
        # Enemy is a child class of Sprite, so this is necessary.
        super().__init__() # NEW!

        # This allows us to get any enemy settings from the
        # settings.py file.
        self.settings = game_instance.settings # NEW!

        # Get the surface to draw to.
        self.surface = game_instance.surface # NEW!
        self.surface_rect = self.surface.get_rect() # NEW!

        # Establish the boundaries
        self.top_boundary = self.settings.top_boundary # NEW!
        self.bottom_boundary = self.settings.bottom_boundary # NEW!
        self.left_boundary = self.settings.left_boundary # NEW!
        self.right_boundary = self.settings.right_boundary # NEW!

        # How large do we wish to scale the enemy?
        self.scale = self.settings.enemy_scale_factor # NEW!

        # Levels of difficulty
        # we are going to use these so much, I decided to create
        # local copies here in the Enemy class.
        self.RED = self.settings.ENEMY_RED # NEW!          # 0
        self.PURPLE = self.settings.ENEMY_PURPLE # NEW!    # 1
        self.BLUE = self.settings.ENEMY_BLUE # NEW!        # 2
        self.DEAD = self.settings.ENEMY_DEAD # NEW!        # -1

        # The gator level determines whether it is a
        # Recky, Plecky, or Blecky
        if gator_level is not None: # NEW!
            self.level = gator_level # NEW!
        else: # NEW!
            # default level if nothing is passed in.
            self.level = self.RED # NEW!

        # we do want a record of the original level
        # if it is a Plecky, or a Blecky for scoring purposes.
        self._original_level = self.level # NEW!
```

Ok, this takes care of retrieving the enemy settings, drawing to the correct surface, top and bottom boundaries for collision detection, the scale factor, and also the level control. `self.RED` will yield a Recky, `self.PURPLE` will yield a Plecky, and `self.BLUE` will yield a Blecky.

Why `gator_level=None` and `is not None`? `None` is Python's way of saying "nothing was passed in." We cannot just write `if gator_level:` here, because Recky's level is `0`, and Python treats `0` as `False`. With `is not None`, a level of `0` is still a level.

Next, up..

```python
# project_1/enemy.py
# --snip--
        # continue in __init__()
        # grab the entire enemy spritesheet.
        self.sheet = pygame.image.load(os.path.join("images", "enemy_gator.png")) # NEW!

        """
        I wanted to find a way to slow down the mouth animation that did not
        depend on the StopWatch class. This is alternative technique you might
        like. Each list below is 12 frames long. Therefore, if the game clock
        is running at 60 FPS, then 12/60 of a second is the time it will take
        for the mouth animation. 0 represents mouth close, 1 represents mouth
        open.
        """
        # A potential weakness here is that it introduces
        # magic numbers.
        self.key_frames_mouth_closed = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] # NEW!
        self.key_frames_mouth_opened = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1] # NEW!

        """
        This is the list we will actually use. For now it is set to the
        mouth closed key frame list
        """

        self.key_frames = self.key_frames_mouth_closed # NEW!
        self.current_frame = 0 # NEW!
```

## Re-implementation of get image

Now we need to implement the `get_image()` method. Don't worry, it will look basically the same as it did for `gator.py` and `fireball.py`. Save :floppy_disk:  your work and then scroll down to the `get_image()` method in your `enemy.py` file. Let's implement it now.

```python
# project_1/enemy.py
# --snip-- replace the `pass` in get_image()
    def get_image(self, col_x, row_y, width, height, scale, color):
        image = pygame.Surface((width, height)).convert_alpha() # NEW!
        image.blit(
            self.sheet, (0, 0), ((col_x * width), (row_y * height), width, height)
        ) # NEW!
        image = pygame.transform.scale(image, (width * scale, height * scale)) # NEW!
        image.set_colorkey(color) # NEW!

        return image # NEW!
```

## Implementing the load frames method

Up next, we need to load the correct frames from the spritesheet depending on the level that was set for the enemy gator. This means that we load from **row** 0 if it is Recky, row 1 if it is a Plecky, and row 2 if it is a Blecky. The two columns in that row give us the mouth closed and mouth open frames. Save :floppy_disk:  your work at this time and scroll down to the `load_frames()` method. We are going to implement this now.

```python
# project_1/enemy.py
# --snip-- replace the `pass` in load_frames()
    def load_frames(self):
        # the scope of row is set to this method only.
        # The row number determines the color of the gator.
        row = self.level # NEW!

        # we are going to return a list of two images.
        # Either Recky - mouth open and closed,
        # Plecky - mouth open and closed, OR
        # Blecky - mouth open and closed.
        return [
            self.get_image(
                0,
                row,
                self.settings.enemy_width,
                self.settings.enemy_height,
                self.settings.enemy_scale_factor,
                self.settings.alpha_color,
            ),
            self.get_image(
                1,
                row,
                self.settings.enemy_width,
                self.settings.enemy_height,
                self.settings.enemy_scale_factor,
                self.settings.alpha_color,
            ),
        ] # NEW!
```

## Back to our initialization method

Save :floppy_disk:  all your work. We can now return to where we left off in the `__init__()` method. The next set of steps would not make sense until we had implemented `get_image()` and `load_frames()`, now that those are in place, let's scroll back up to the `__init__()` method and continue where we left off.

```python
# project_1/enemy.py
# --snip-- at the end of the __init__() method.
        self.key_frames = self.key_frames_mouth_closed
        self.current_frame = 0

        """
        This is why the implementation of load_frames was necessary. It loads
        the correct frames of animation dependent on the gator's level number.
        """
        self.frames = self.load_frames() # NEW!
        self.rect = self.frames[0].get_rect() # NEW!

        # remember that creating floats keeps the animation from being
        # jittery.
        self.x = float(self.rect.x) # NEW!
        self.y = float(self.rect.y) # NEW!
        self.width = float(self.rect.width) # NEW!
        self.height = float(self.rect.height) # NEW!
```

Phew! That was a handful, but we still have a long way to go. We want to make sure everything is still working with that game that we have, so save your `enemy.py` file and then open the `main.py` file. At the top, add in the following import statement.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
# --snip-- with the other imports at the top
from fireball import Fireball
from enemy import Enemy # NEW
```

Save :floppy_disk:  and run the file. Hopefully you have no typos or indentation errors, but if you do, then now is the time to track them down and take care of them. Do not proceed any further until the game runs smoothly. You won't see any enemies on the screen because we haven't finished the process yet. All we have done up to this point is give the enemy some attributes and some image data.

Save all your work and then return to the `enemy.py` file.

## Create just one enemy for now

Now, the goal here is to draw one, count em, just one enemy to the screen at this time. If we can get one drawn, then from there we can create the fleet. To do this, we need to first implement the `set_position()` and `blitme()` methods in the `enemy.py` file. Scroll down until you see the `set_position()` method. Here is the implementation.

<!-- image pending John's OK: ../static/images/enemy.py.png -->

```python
# project_1/enemy.py
# --snip--
    def set_position(self, x, y):
        self.x = float(x) # NEW!
        self.y = float(y) # NEW!
        self.rect.x = self.x # NEW!
        self.rect.y = self.y # NEW!
```

Now find the `blitme()` method. Here is the implementation.

```python
# project_1/enemy.py
# --snip--
    def blitme(self):
        self.surface.blit(self.frames[self.key_frames[self.current_frame]], self.rect) # NEW!
```

Save :floppy_disk:  your work and then go back to the `main.py` file. Here is the plan.

* You have already taken care of importing the Enemy class. (If not, add that import statement in now.)
* Next we create a sprite Group object to hold our enemies.
* Then we make a new method for our Game class called `create_enemy()`.
* We use this method to create an enemy, and then we must draw the enemy to the screen, using its `blitme()` method.

Add the following line of code in the `__init__()` method of `main.py`

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
# --snip-- inside __init__()
        self.fireballs = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group() # NEW

        ### TEMPORARY ###
        self.enemies.add(self.create_enemy(100, 100, 0)) # NEW
# --snip--
```

Next, we need to create the `create_enemy()` method. I placed mine after my `_check_key_up_events()` method. (Python reads the whole class before `__init__()` runs, so it is fine that `create_enemy()` is written further down than the line that uses it.) Remember that indentation is very important. The method needs to belong to the `Game` class, but not indented too far so as to be a part of any other method.

```python
# project_1/main.py
# This method is all NEW!
    def create_enemy(self, x, y, level=None):
        enemy = Enemy(self, level)
        enemy.set_position(x, y)
        return enemy
```

Now, we want to draw the enemy using its `blitme()` method. Save :floppy_disk:  all your work and then scroll down to find the `_draw_items()` method.

```python
# project_1/main.py
# --snip-- inside _draw_items()
        # draw the fireballs
        if self.number_of_fireballs > 0:
            for fireball in self.fireballs:
                fireball.blitme()

        # draw the enemy gators
        for enemy in self.enemies: # NEW
            enemy.blitme() # NEW
# --snip--
```

Now save all your work and run the game. You should get the following output.

_[Picture coming soon: One Enemy For Now]_
<!-- image pending John's OK: ../static/images/one_enemy_for_now.png -->

_"You sneaky gator!"_

## Check if the level code is working

We need to see if the _level_ data is working so, go back to the `__init__()` method for our `Game` class and make the following changes.

```python
# project_1/main.py
# --snip-- inside __init__()
        ### TEMPORARY ###
        self.enemies.add(self.create_enemy(100, 100, 0)) # NEW
        self.enemies.add(self.create_enemy(150, 100, 1)) # NEW
        self.enemies.add(self.create_enemy(200, 100, 2)) # NEW
```

Save :floppy_disk:  all your work and run the game file again.

_[Picture coming soon: Level Code Is Working]_
<!-- image pending John's OK: ../static/images/level_code_is_working.png -->

_"This is getting serious!"_

Our level code is working! Hurrah! Now we can make the fleet! Return to the `__init__()` method in the `main.py` file and remove the three lines in the `### TEMPORARY ###` section that add in the three gators. Up next, is the `create_enemy_fleet()` method.

## Create the enemy fleet

We are now going to create our enemy fleet. The first column we build sits at the far right and will contain just blue gators (Blecky), the next purple (Plecky), and the final column, closest to our hero, will all be red (Recky).

> [!NOTE]
> **Important Note!:** Before going further, go back up inside the `main.py` `__init__()` method and delete the TEMPORARY enemies you created in the previous step. Save :floppy_disk: your file and then proceed from here.

We need a fancy way to calculate the number of gators that we can fit into one column. We don't want them to spill off the screen. We also need to take into account that there will be a scoreboard panel at the top, and a small panel at the bottom to hold other information for us. This means ultimately, that we will have to grab the screen height, subtract off the panel top height, the top padding and the bottom padding, then divide by the height of the enemy gator. Convert this to an integer and this gives us the number of gators we can have in a single column. 

Here is an illustration of what we are trying to do with a mathematical formula.

_[Picture coming soon: Number of Gators Per Column]_
<!-- image pending John's OK: ../static/images/calculating_number_of_gators_in_a_column.png -->

Next, we want to separate each column by 50% of the gator's width. This will be easy enough. Before we begin creating the next column, we simply move the x value to the left by 1.5 gator widths (that is 100% for the gator, plus 50% for the gap). Here is the code for `create_enemy_fleet()`.

```python
# project_1/main.py
# The code block below is all NEW!
    def create_enemy_fleet(self):
        # Creates the enemy fleet.

        """
        We create a dummy enemy at the beginning because we need to get the
        dimensions that an enemy gator will take up on the screen. This also
        helps us calculate the starting_x value for the first column.
        """
        level = self.settings.ENEMY_BLUE
        enemy = self.create_enemy(0, 0, level)

        # Start at the right edge, minus one gator width,
        # minus the right padding.
        starting_x = (
            self.settings.screen_width
            - enemy.width
            - self.settings.screen_padding_right
        )

        for i in range(0, 3):

            # We need to get a starting_y position for our current column.
            starting_y = (
                self.settings.top_boundary + self.settings.screen_padding_top
            )

            # this is the formula we illustrated above.
            number_of_enemies_in_column = int(
                (
                    self.settings.screen_height
                    - self.settings.top_boundary
                    - self.settings.tp
                    - self.settings.bp
                )
                / (enemy.height)
            )

            # This loop creates one column full of enemies.
            for j in range(0, number_of_enemies_in_column):
                enemy = self.create_enemy(
                    starting_x, starting_y + j * enemy.height, level
                )
                self.enemies.add(enemy)
            level -= 1
            # Hmmm, magic numbers again...
            starting_x -= 1.5 * enemy.width
```

> [!NOTE]
> **Note:** Notice the parentheses `( )` around the long math for `starting_x` and `starting_y`. In Python, you may only split one long line across several lines when it is wrapped in parentheses. Without them, Python thinks each line is a brand new statement, and you get an `IndentationError` or a `SyntaxError`.

Now return to the very end of the `__init__()` method in the `main.py` file, and add in the following line.

```python
# project_1/main.py
# --snip-- at the end of the __init__() method.
            self.guides.add(guide)

        # Game clock
        self.clock = pygame.time.Clock()

        # Create the Baddie Fleet!
        self.create_enemy_fleet() # NEW
```

Save :floppy_disk:  all your work and run the file.

_[Picture coming soon: There Be Gators!]_
<!-- image pending John's OK: ../static/images/there_be_gators!.png -->

_"There be gators in them waters!"_

## Lesson Checkpoint

Before you move on to Lesson 6, make sure **all** of these work:

- [ ] When the game starts, three columns of baddies fill the right side of the screen: red closest to our hero, then purple, then blue on the far right.
- [ ] Each column has 8 gators, and none of them overlap the gray top panel or spill off the bottom.
- [ ] The three `### TEMPORARY ###` test gators are gone from `__init__()`.
- [ ] Everything from Lessons 1 to 3 still works.

## Common Mistakes

> [!WARNING]
> **Common Mistakes (and how to fix them)**
>
> * **`IndentationError: unexpected indent` or `SyntaxError` in `create_enemy_fleet()`.** A long line was split without parentheses. Wrap the whole expression in `( )` as shown, or type it on one line.
> * **Every gator is red.** Check `if gator_level is not None:` in `enemy.py`. With the old `if gator_level:` a level of `0` is treated as "nothing," and you also need to pass `level` into `Enemy(self, level)` inside `create_enemy()`.
> * **`AttributeError: 'Game' object has no attribute 'create_enemy'`.** `create_enemy()` is indented inside another method. Line its `def` up with the other methods of `Game`.
> * **`AttributeError: 'Enemy' object has no attribute 'sheet'`.** In `__init__()`, the `self.sheet = ...` line must come _before_ `self.frames = self.load_frames()`.
> * **The gators are blank or striped.** Check the row and column numbers in `load_frames()`, and that `enemy_width` is `32` and `enemy_height` is `23` in `settings.py`.
> * **The gators are drawn but invisible behind the water.** Draw the enemies _after_ `self.surface.fill(...)` in `_draw_items()`.
> * **Two fleets on top of each other.** You call `self.create_enemy_fleet()` twice in `__init__()`. Keep only one.

## Beyond Python

### The Good Ole - Cathode Ray Tube

The cathode ray tube (CRT) was the primary technological marvel for television and gaming from the 1950s through the early 2000s. Scientists in Germany began experimenting with glowing "cathode rays" inside glass tubes in the 1850s, and in 1897 German physicist Karl Ferdinand Braun built the first cathode ray tube that could draw a moving dot of light on a screen. Engineers spent the next several decades turning his invention into the televisions and computer monitors many of us grew up with.

So, what were the components of the CRT, and how did they work?

1. Electron Gun: At the narrow back end of the tube sits an electron gun. A heated piece of metal (the cathode) gives off electrons through a process called _thermionic emission_, and the gun shapes them into a tight, fast beam.

2. Vacuum-Sealed Tube: The glass tube has almost all of the air pumped out of it. High-quality vacuum sealing was crucial. If air got in, the electrons would crash into air molecules and the beam would never make it to the screen.

3. Phosphor Screen: The inside of the front glass is coated with _phosphors_, materials that glow when electrons hit them. A color TV uses tiny red, green, and blue phosphor dots, which is where our RGB colors come from!

4. Electron Painting Mechanism: Magnets (called deflection coils) bend the beam so it sweeps across the screen one row at a time, from top to bottom, many times every second. This allowed the process to "paint with electrons." The scanning occurs so quickly that the human eye perceives a seamless image. However, if you record a functioning CRT with a video camera, you can detect scan lines that reveal this process in action.

_[Picture coming soon: CRT]_
<!-- image pending John's OK: ../static/images/CRT.png -->

_A classical cathode ray tube television from the 90's._

## Challenge

**Challenge 1:** Can you alter the scales so that the hero gator, and the enemy gators are reduced in size to be 5/6 of the original scale?

**Challenge 2:** Can you alter the `create_enemy_fleet()` method so that the enemy gators are created in an alternating pattern? Red, Purple, Blue, Red, Purple, Blue, ... etc?

## Summary

In this lesson we learned that..

* There is an alternate way of timing animation by using key frame lists.
* We can load frames from a spritesheet _selectively_.
* We should test our code as we develop it. It is bad policy to try to write it all at once and then test it. We tested our code in this lesson when we drew one gator, and then tried to draw all three different types.
* You can use inner loops to generate columns of sprites.

**Projected Lesson Read Time: Relative to each student.**

&#169; 2025 LogosTeach - All Rights Reserved
