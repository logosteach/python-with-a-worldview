---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-12-06
chapter_number: 10
lesson_number: 8
lesson_title: Time To Keep Score
---

# Time To Keep Score

> [!NOTE]
> **Note:** Make sure to try each of these code snippets below on your own. Don't just read. Do! You will learn more from typing the code and making mistakes along the way than you will from just reading.

> [!IMPORTANT]
> **Updated Lesson (December 2026).** This online version of the lesson replaces the printed textbook version. Every step was re-tested with **Python 3.13** and **pygame-ce 2.5** (2.5.8), the Community Edition of Pygame. If the textbook and this page disagree, follow this page.

## Lesson Outline

- [Time To Keep Score](#time-to-keep-score)
  - [Lesson Outline](#lesson-outline)
  - [Introduction](#introduction)
  - [A free game font](#a-free-game-font)
  - [From text to bitmap](#from-text-to-bitmap)
  - [Keeping some stats](#keeping-some-stats)
  - [Scaffolding the scoreboard](#scaffolding-the-scoreboard)
  - [Creating and drawing gator icons](#creating-and-drawing-gator-icons)
    - [Display score, high score, and level number](#display-score-high-score-and-level-number)
  - [I'm Hit!](#im-hit)
  - [Save high score and up the level](#save-high-score-and-up-the-level)
  - [Lesson Checkpoint](#lesson-checkpoint)
  - [Common Mistakes](#common-mistakes)
  - [Beyond Python](#beyond-python)
    - [Surf Board Stan](#surf-board-stan)
  - [Challenge](#challenge)
  - [Summary](#summary)

## Introduction

Luke 12:7 (NKJV) - "But the very hairs of your head are all numbered. Do not fear therefore; you are of more value than many sparrows."

In this lesson we are going to install a classic looking video game font from the earlier era of arcade games. We are also going to create a way to record and display the points awarded to the hero as he fights the baddies, and also a way to display and save the high score obtained. Let's get started!

> [!NOTE]
> **Note:** Some of the lines of code in this lesson are _loooooong._ This means that that line will break to a new line. This is only because the code is being printed out into a document of limited width. In your code editor, for those lines that break, it will be preferable if you type the long lines in a single line.

## A free game font

We will download and use an open source font made to resemble classic arcade text. The font name is `PressStart2P`. It is free to use (it comes with the SIL Open Font License). You can download it from the following link: [PressStart2P](https://fonts.google.com/specimen/Press+Start+2P)

1. On that page, click **Get font**, then **Download all**. A `.zip` file will download.
2. Open the `.zip` file. Inside you will find a file named `PressStart2P-Regular.ttf`.
3. In your `project_1` folder, create a new folder named `fonts` (right next to your `images` folder).
4. Copy `PressStart2P-Regular.ttf` into the `fonts` folder. The file name must match exactly.

Why put the font inside our project instead of installing it on the computer? Two reasons. First, it works the same on Windows and macOS, and you do not need permission to install software. Second, if you share your game with a friend, the font travels with it!

> [!TIP]
> **Optional:** If you would like to use the font in other programs too, you may also install it on your computer. Our code checks the `fonts` folder first, and if the file is not there, it asks the computer for an installed copy. (If neither is found, Pygame quietly uses its plain built-in font, so the game will still run. It just won't look as cool.)
>
> 1. [Install Font on Windows](https://www.howtogeek.com/787939/how-to-install-fonts-on-windows-10/)
> 2. [Install Font on Macintosh](https://www.howtogeek.com/install-manage-mac-fonts/)
> 3. [Install Font on Linux](https://www.geeksforgeeks.org/how-to-install-fonts-on-linux/)

_[Picture coming soon: PressStart2P]_
<!-- image pending John's OK: ../static/images/pressStart2P.png -->

## From text to bitmap

Pygame has some feature rich methods that will allow us to convert a string into a bitmap image. This allows us to draw this text image to our scoreboard so the player can see how many points they are accumulating.

## Keeping some stats

First, we are going to create an object that can hold the basic statistics that are relevant to our game. The statistical attributes that we are interested in are: `score`, `high_score`, `game_level`, and `remaining_lives`. Therefore, our stats instance will not be very long. 

<!-- image pending John's OK: ../static/images/stats.py.png -->

```python
# project_1/stats.py
# This code block is all NEW !
import os

class Stats:
    """Hold the numbers our game needs to remember: lives, score, level, and high score."""

    def __init__(self, game_instance):
        """Set up the starting numbers for a brand new game."""
        self.settings = game_instance.settings

        # lives, score, and level all start here.
        self.reset_stats()

        # The high score is NOT part of reset_stats(). It lives on
        # from game to game, so we always try to load it from a file.
        self.score_file_name = os.path.join("saved_resources", "high_score.txt")
        self.high_score = self.load_high_score()

    def load_high_score(self):
        # No file yet? Then nobody has set a high score. Start at 0.
        if not os.path.exists(self.score_file_name):
            return 0

        with open(self.score_file_name) as f:
            high_score = f.readline().strip()

        # An empty file (or a file with something odd in it) also means 0.
        if high_score.isdigit():
            return int(high_score)
        else:
            return 0

    def save_high_score(self):
        # Make the saved_resources folder if it is missing.
        os.makedirs("saved_resources", exist_ok=True)
        with open(self.score_file_name, "w") as f:
            f.write(str(self.high_score))

    def reset_stats(self):
        """Put lives, score, and level back to their starting values."""
        self.remaining_lives = self.settings.max_lives
        self.score = 0
        self.game_level = 1

    def next_level(self):
        self.game_level += 1

    def get_level(self):
        return self.game_level

    def reduce_lives_by_number(self, number=1):
        self.remaining_lives -= number
        self.remaining_lives = max(self.remaining_lives, 0)
```

Notice that in the `__init__()` method we have an attribute named `score_file_name`. Now we need to create a folder at the root project level named `saved_resources` and inside this folder, create an empty text file called `high_score.txt`. Go ahead and do this now before proceeding. (If you forget, the game will still start with a high score of 0 and make the folder for you the first time it saves. But it is good practice to set it up yourself.)

_[Picture coming soon: saved_resources]_
<!-- image pending John's OK: ../static/images/saved_resources.png -->

_Don't forget to make the folder and the text file inside. Also, make sure this folder is at the same root level as the images folder._

Now that we have a mechanism for keeping our game statistics, let's create the instance that will draw these elements to the screen as one unified section at the top of the screen. The `Scoreboard`

## Scaffolding the scoreboard

<!-- image pending John's OK: ../static/images/scoreboard.py.png -->

```python
# project_1/scoreboard.py
# This code block is all NEW !

import os
import pygame.font
from pygame.sprite import Group
from gator import Gator

class Scoreboard:
    """The top panel: gator lives on the left, high score in the middle,
    score on the right, plus the level number down in the bottom corner."""

    def __init__(self, game_instance):
        """Grab what the panel needs from the game."""
        self.game_instance = game_instance
        self.surface = game_instance.surface
        self.screen_rect = self.surface.get_rect()
        self.settings = game_instance.settings
        self.bg_panel_rect = pygame.Rect(
            0, 0, self.settings.bg_panel_width, self.settings.bg_panel_height
        )

        self.stats = game_instance.stats

        # Dark text on the gray panel, in our arcade font.
        self.text_color = self.settings.midnight
        self.font = self.load_game_font(self.settings.score_board_font_size)

        # Run our preparation methods.
        self.prep_gator_icons()

    def load_game_font(self, size):
        """Use the font file in our fonts folder if it is there.
        If not, ask the computer for an installed copy."""
        font_path = os.path.join("fonts", self.settings.game_font_file)
        if os.path.exists(font_path):
            return pygame.font.Font(font_path, size)
        return pygame.font.SysFont(self.settings.game_font, size)

    def prep_gator_icons(self):
        """How many gators are left?"""
        pass

    def prep_game_level(self):
        """Build the picture of the level number."""
        pass

    def prep_score(self):
        """Build the picture of the score."""
        pass

    def prep_high_score(self):
        """Build the picture of the high score."""
        pass

    def check_high_score(self):
        """Did the player just beat the high score?"""
        pass

    def blitme(self):
        """Draw the whole panel onto the game surface."""
        pass
```

We are going to save the high score the user gets into a text file in a folder named: `saved_resources`. This folder should be added at the same level as the `images` folder. Your project tree should look _more or less_ like this when you add in the folder.

Add in the `saved_resources` folder now to your project.

_[Picture coming soon: saved resources]_
<!-- image pending John's OK: ../static/images/saved_resources_tree.png -->

## Creating and drawing gator icons

We want to visually display to the user how many lives remain for our hero. This is where the `prep_gator_icons()` method comes into play.

<!-- image pending John's OK: ../static/images/scoreboard.py.png -->

```python
# project_1/scoreboard.py
# --snip-- replace the `pass` in these two methods
    def prep_gator_icons(self):
        """How many gators are left?"""

        # This sprite group will hold the gator icons.
        self.gators = Group() # NEW !
        for gator_number in range(self.stats.remaining_lives): # NEW !
            gator = Gator(self.game_instance) # NEW !
            gator.rect = gator.image.get_rect() # NEW !

            # This will distribute the icons evenly enough
            # on the screen.
            gator.rect.x = self.settings.screen_padding_left + gator_number * (
                gator.rect.width + self.settings.gator_icon_gap
            ) # NEW !

            gator.rect.y = self.settings.screen_padding_top // 2 # NEW !

            self.gators.add(gator) # NEW !
# --snip--

    def blitme(self):
        """Draw the whole panel onto the game surface."""
        self.surface.fill(self.settings.bg_panel_color, self.bg_panel_rect) # NEW !
        self.gators.draw(self.surface) # NEW !
```

Next, we need to create an instance of `stats` and `scoreboard` in our `main.py` file. Let's open that file and head into the end of our `__init__()` method.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
from enemy import Enemy
from stats import Stats # NEW !
from scoreboard import Scoreboard # NEW !
# --snip--
# inside __init__() method
        # Game Clock
        self.clock = pygame.time.Clock()

        # The stats instance must be instantiated first because
        # the scoreboard instance depends upon it.
        self.stats = Stats(self) # NEW !
        self.score_board = Scoreboard(self) # NEW !

        # Create the Baddie Fleet!
        self.reset_stage()
# --snip--
```

Next, we head into our `_check_hero_enemy_collisions()` method and give the following update. We are also going to create a brand new method named `_lose_a_life()`, because there are **two** ways our hero can lose a life: a baddie touches him, or a baddie slips past him and reaches the left boundary.

```python
# project_1/main.py
# --snip--
    def _check_hero_enemy_collisions(self):
        a_collision = pygame.sprite.spritecollideany(
            self.gator, self.enemies
        )

        if a_collision:
            self._lose_a_life() # NEW ! (this replaces self.reset_stage())

    # This method is all NEW !
    def _lose_a_life(self):
        # Our hero was caught, or a baddie slipped past him.
        self.stats.reduce_lives_by_number()
        self.score_board.prep_gator_icons()
        self.reset_stage()
```

Now let's use `_lose_a_life()` for the left boundary too. Find `_check_fleet_boundary_collision_event()` and make this change.

```python
# project_1/main.py
# --snip--
    def _check_fleet_boundary_collision_event(self):
        for enemy in self.enemies:
            if enemy._check_top_and_bottom_edges():
                return True
            elif enemy._check_left_edge():
                self._lose_a_life() # NEW ! (this replaces self.reset_stage())
                return False
        return False
```

Finally, go into the `_draw_items()` method in the `main.py` file and add in the following line of code.

```python
# project_1/main.py
# --snip-- inside _draw_items()
        if self.toggle_guides:
            for guide in self.guides:
                guide.blitme(self.surface)

        self.score_board.blitme() # NEW !

        self.screen.blit(
            pygame.transform.scale(self.surface, self.settings.scale_size),
            (0, 0)
        )
# --snip--
```

And now we have gator icons in the upper-left hand corner! Each time our hero gets hit by an enemy gator, or a baddie reaches the left boundary, the number of icons should reduce by 1. (For now, when the icons run out the game just keeps going. We will fix that in the next lesson.)

_[Picture coming soon: Gator Icons]_
<!-- image pending John's OK: ../static/images/chp_10_gator_icons.png -->

### Display score, high score, and level number

Next, we will display the score, the high score, and the level number the player is on. This is where our `prep` methods comes in. In each `prep` method, we are going to transform our score integers into strings, and then from strings into bitmaps (images that can be drawn to the screen). Let us return again to our `scoreboard.py` file and edit the following methods.

<!-- image pending John's OK: ../static/images/scoreboard.py.png -->

```python
# project_1/scoreboard.py
# --snip-- replace the `pass` in these three methods
    def prep_game_level(self):
        """Build the picture of the level number."""
        level_str = f"Level {self.stats.game_level}" # NEW !
        self.level_image = self.font.render(
            level_str, True, self.settings.white, self.settings.water_color
        ) # NEW !

        # The level goes in the bottom right corner, down in the water.
        self.level_rect = self.level_image.get_rect() # NEW !
        self.level_rect.right = self.screen_rect.right - 10 # NEW !
        self.level_rect.bottom = self.screen_rect.bottom - self.settings.screen_padding_bottom # NEW !

    def prep_score(self):
        """Build the picture of the score."""
        # Number to words first. The :, puts commas in, like 1,250.
        score_str = f"{self.stats.score:,}" # NEW !
        # Now turn those words into a picture with font.render().
        self.score_image = self.font.render(
            score_str, True, self.text_color, self.settings.bg_panel_color
        ) # NEW !

        # The score sits on the right side of the gray panel.
        self.score_rect = self.score_image.get_rect() # NEW !
        self.score_rect.right = self.screen_rect.right - 20 # NEW !
        self.score_rect.top = self.settings.screen_padding_top # NEW !

    def prep_high_score(self):
        """Build the picture of the high score."""
        high_score = self.stats.high_score # NEW !
        high_score_str = f"{high_score:,}" # NEW !
        self.high_score_image = self.font.render(
            high_score_str, True, self.text_color, self.settings.bg_panel_color
        ) # NEW !

        # The high score sits in the middle of the gray panel.
        self.high_score_rect = self.high_score_image.get_rect() # NEW !
        self.high_score_rect.top = self.settings.screen_padding_top # NEW !
        self.high_score_rect.centerx = self.screen_rect.centerx # NEW !
```

The process here is pretty simple, first convert the integer to a string. Next, convert the string to an image using the `font.render()` method. Finally, establish its location on the screen.

Now it is time to update our `blitme()` method to account for these new items.

```python
# project_1/scoreboard.py
# --snip--
    def blitme(self):
        """Draw the whole panel onto the game surface."""
        self.surface.fill(self.settings.bg_panel_color, self.bg_panel_rect)
        self.gators.draw(self.surface)
        self.surface.blit(self.high_score_image, self.high_score_rect) # NEW !
        self.surface.blit(self.score_image, self.score_rect) # NEW !
        self.surface.blit(self.level_image, self.level_rect) # NEW !
```

Ok, now it's time to do a check for our high score. The reasoning is simple. If the current game score is ever higher than the high score, then update the high score. First we update the `check_high_score()` method.

```python
# project_1/scoreboard.py
# --snip--
    def check_high_score(self):
        """Did the player just beat the high score?"""
        if self.stats.score > self.stats.high_score: # NEW !
            self.stats.high_score = self.stats.score # NEW !
            self.prep_high_score() # NEW !
```

Next, we return to our `__init__()` method and run these methods at the end.

```python
# project_1/scoreboard.py
# --snip-- at the end of __init__()
        # Build every panel picture once, so blitme() has something to draw.
        # (These four lines replace the single self.prep_gator_icons() line.)
        self.prep_score() # NEW !
        self.prep_high_score() # NEW !
        self.prep_game_level() # NEW !
        self.prep_gator_icons()
```

Save :floppy_disk:  all your files, and then run the game. You should see a high score and a regular score of 0 in the top panel of the game window.

## I'm Hit!

Now, when do we begin scoring in our game? When an enemy has been hit by a fireball. When an enemy is hit with a fireball we run the `is_hit()` method. This means that we need to update the `is_hit()` method with scoring information.

Notice that we grab the hit points **before** we demote the gator. A fireball that hits Blecky earns Blecky's 30 points, not Plecky's 20. Then, if that hit took him out, we add the bonus points for the color he _started_ the stage as. That is what `_original_level` is for.

<!-- image pending John's OK: ../static/images/enemy.py.png -->

```python
# project_1/enemy.py
# --snip-- replace your is_hit() method with this one
    def is_hit(self):
        # Points for the hit, based on his color BEFORE he is demoted.
        score = self.get_hit_score() # NEW !

        self.demote()

        # Bonus points if that hit took him out.
        if self.level == self.DEAD: # NEW !
            score += self.get_kill_score() # NEW !

        return score # NEW !
```

Now, we need to implement the `get_kill_score()` and `get_hit_score()` methods.

```python
# project_1/enemy.py
# --snip-- replace the `pass` in these two methods
    def get_kill_score(self):
        if self._original_level == self.BLUE: # NEW !
            return self.settings.blue_enemy_pts # NEW !

        elif self._original_level == self.PURPLE: # NEW !
            return self.settings.purple_enemy_pts # NEW !

        else: # NEW !
            return self.settings.red_enemy_pts # NEW !

    def get_hit_score(self):
        if self.level == self.BLUE: # NEW !
            return self.settings.blue_enemy_hit_by_fireball # NEW !
        elif self.level == self.PURPLE: # NEW !
            return self.settings.purple_enemy_hit_by_fireball # NEW !
        else: # NEW !
            return self.settings.red_enemy_hit_by_fireball # NEW !
```

Now we can finally go to our `main.py` file and update the `_check_enemy_hit_by_fire_ball()` method.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
# --snip-- inside the _check_enemy_hit_by_fire_ball() method
            if collided_enemy:
                self.fireballs.remove(fireball)
                self.number_of_fireballs -= 1
                self.number_of_fireballs = max(0, self.number_of_fireballs)

                # Remove the dead ones, update the score.
                self.stats.score += collided_enemy.is_hit() # NEW !
                if collided_enemy.level == collided_enemy.DEAD:
                    self.enemies.remove(collided_enemy)

                self.score_board.prep_score() # NEW !
                self.score_board.check_high_score() # NEW !
```

Save :floppy_disk: all your work and run the game. You should see a display panel that contains your lives at the top, along with the high score in the middle and your current score at the right hand side of the screen. In the bottom right is the level number.

_[Picture coming soon: Scoreboard Working]_
<!-- image pending John's OK: ../static/images/scoreboard%20updated.png -->

## Save high score and up the level

Now we have just a couple more things to accomplish. When we wipe out the fleet, the level number needs to increase, and we need to make sure to save the high score before the game quits. Let's first focus on increasing the level number when we wipe out the fleet. This is going to be easy.

```python
# project_1/main.py
# --snip--
    def _check_if_fleet_destroyed(self):
        # If the fleet is destroyed, move to the next level.
        if not self.enemies:
            self.stats.next_level()  # NEW !
            self.score_board.prep_game_level() # NEW !
            self.reset_stage()
```

Save :floppy_disk: your work and run the game. Take some time to wipe out the fleet and you should see the level number increase.

Finally, to save our high score when the player quits, we will run our `save_high_score()` method in two places: when the window's close button is clicked, and when the `q` key is pressed. (In the next lesson we will also save it at "game over.")

```python
# project_1/main.py
# --snip--
    def _check_events(self):
        # Respond to the keyboard and the mouse.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.stats.save_high_score() # NEW !
                sys.exit()
# --snip--
    def _check_key_down_events(self, event):
        if event.key == pygame.K_q:
            self.stats.save_high_score() # NEW !
            self.running = False
# --snip--
```

Now save :floppy_disk: all your work, shoot a few baddies, then quit the game with 'q'. Restart the game and the high score should be saved.

## Lesson Checkpoint

Before you move on to Lesson 9, make sure **all** of these work:

- [ ] The gray panel at the top shows three gator icons on the left, the high score in the middle, and your score on the right, in the blocky arcade font.
- [ ] "Level 1" shows in the bottom right corner.
- [ ] Knocking out a Recky with one fireball adds 60 points (10 for the hit + 50).
- [ ] When a baddie touches our hero **or** reaches the left boundary, one gator icon disappears.
- [ ] Wiping out the whole fleet changes the level to "Level 2."
- [ ] Shoot a few baddies, press `q`, and run the game again. Your high score is still there.

Your project should now look like this:

<pre class="console">
project_1/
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
> * **`AttributeError: 'Game' object has no attribute 'number_of_fire_balls'`.** The printed book spelled it two different ways. Use `self.number_of_fireballs` (no underscore between "fire" and "balls") everywhere.
> * **`AttributeError: 'Game' object has no attribute 'stats'`.** In `__init__()`, `self.stats = Stats(self)` must come _before_ `self.score_board = Scoreboard(self)`, and both must come before `self.reset_stage()`.
> * **`AttributeError: 'Scoreboard' object has no attribute 'score_image'`** (or `level_image`). The `prep_score()`, `prep_high_score()`, and `prep_game_level()` calls are missing from the end of the scoreboard's `__init__()`.
> * **The numbers show up in a plain font.** The font file is missing or misnamed. It must be `project_1/fonts/PressStart2P-Regular.ttf`, and `game_font_file` in `settings.py` must match it exactly.
> * **The score never changes.** `self.score_board.prep_score()` is missing after `self.stats.score += collided_enemy.is_hit()`. Changing the number does not change the picture until you prep it again.
> * **`TypeError: unsupported operand type(s) for +=: 'int' and 'NoneType'`.** `is_hit()` is missing its `return score` line.
> * **The high score goes back to 0 every time.** You are closing the game a way that skips `save_high_score()`. Use `q` or the window's close button, and check that `saved_resources` is right inside `project_1`.
> * **You lose two or three lives at once.** `_lose_a_life()` must call `self.reset_stage()` so the fleet moves away from our hero.

## Beyond Python

### Surf Board Stan

_[Picture coming soon: Surf Board Stan]_
<!-- image pending John's OK: ../static/images/surf%20board%20stan.gif -->

Surf board stan is a character in a video game that you and a team are developing for a software company. The game that you are creating is a cross between a side scrolling action game and a role playing game.

Stan has multiple attributes that can be increased and modified as the player advances through the game. Here are some of those attributes.

1. Experience Level
2. Energy Level
3. Stamina Level
4. Various Accessories like hats, shorts, shirts, new surfboards, flip-flops, a sonic yo-yo, even a small wooden police box that can move through time and space. :smirk:

The game also has other game attributes, such as the level Stan is currently on, the total number of points the player has earned while playing as Stan, and a collection of friends Stan has made on his adventure through the game. 

All of these attributes need to be saved when the player quits the game so they can resume the game where they left off. It's a big game! There is just one catch. The year is 1980 and placing battery back-ups into game cartridges is not a _thing_ yet. The console your users are playing on has no such thing as a _hard drive_ so the storage has to be done on the cartridge the game comes on with no possible way to store it via battery. What do you do?

Your team decides to come up with a password creation system. When the user is ready to finish the game, they select quit through a menu and a password is generated. The password encodes all the games attributes and is displayed to the screen so the player can write it down with a good old paper and pencil. When the player begins the game again, they type in the password using their controller and they can begin again, _roughly_ where they left off. 

> [!NOTE]
> **Question**: _How do you even begin to encode such a thing?_

> [!TIP]
> **Answer**: One step at a time. Let's begin with the level data.  

How do you encode what level you are on? Well, the game has four worlds, and each world has eight levels. So 4-5 would be world 4, level 5. You could store this information using bits if you wanted to.

For example: 4 in binary is `0100`, and 5 in binary is `0101`. So the byte `01000101` would record a 4 in the first four bits, and a 5 in the last four bits. But we can do better than that! Computers love to count from zero, so let's do the same. Store the world as 0 to 3 instead of 1 to 4, and the level as 0 to 7 instead of 1 to 8. Now world 4 is stored as 3 (`11`, only two bits) and level 5 is stored as 4 (`100`, only three bits). The whole thing fits in five bits: `11100`. Every bit we save makes the password shorter for the player to write down.

Creating a password system like this can be a lot of fun because you get to create the rules for how the information is stored in the password. The limit is only your own imagination!

## Challenge

This challenge will take a bit of work but it will pay off big if you get it to work! Create an effect when an enemy is hit with a fireball or removed from the screen a small image of the number of points flashes on the screen in the upper left hand corner of the enemy gator image. The time interval should be long enough for the player to see the point value, but short enough not to become a nuisance.

## Summary

When Jesus tells the crowds, _"But the very hairs of your head are all numbered..."_ He is revealing that nothing is beyond the Lord's notice. Nothing is too small or insignificant for His attention. You are never too insignificant for Him. If He keeps score of all the hairs on your and every person's head for all of time, then is there any way we can frustrate Him when we go to Him and cry "Abba, Father!"? 

In this lesson we learned..

* How to add a free, third-party font to our project (and, if we want, install it on our computer).
* A stats object can record and keep track of relevant game statistics
* A scoreboard object can be used to display the game statistics in a pre-formatted way.
* We can use image scaling to take an image and scale it down to make icons, or up to make a larger image.
* We can load and save data from and to a file for game usage.

**Projected Lesson Read Time: Relative to the student.**

&#169; 2025 LogosTeach - All Rights Reserved
