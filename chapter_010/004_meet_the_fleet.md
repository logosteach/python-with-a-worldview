---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-12-06
chapter_number: 10
lesson_number: 4
lesson_title: Meet the Fleet
---

# Meet the Fleet

> [!NOTE]
> **Note:** Make sure to try each of these code snippets below on your own. Don't just read. Do! You will learn more from typing the code and making mistakes along the way than you will from just reading.

> [!IMPORTANT]
> **Updated Lesson (December 2026).** This online version of the lesson replaces the printed textbook version. Every step was re-tested with **Python 3.13** and **pygame-ce 2.5** (2.5.8), the Community Edition of Pygame. If the textbook and this page disagree, follow this page.

## Lesson Outline

- [Meet the Fleet](#meet-the-fleet)
  - [Lesson Outline](#lesson-outline)
  - [Introduction](#introduction)
  - [Introducing Recky, Plecky, and Blecky](#introducing-recky-plecky-and-blecky)
  - [Recky](#recky)
  - [Plecky](#plecky)
  - [Blecky](#blecky)
  - [Fleet formation and motion](#fleet-formation-and-motion)
  - [Make a plan](#make-a-plan)
  - [Enemy spritesheet](#enemy-spritesheet)
  - [Scaffolding the enemy class](#scaffolding-the-enemy-class)
  - [Lesson Checkpoint](#lesson-checkpoint)
  - [Common Mistakes](#common-mistakes)
  - [Beyond Python](#beyond-python)
  - [Challenge](#challenge)
  - [Summary](#summary)

## Introduction

Psalm 27:3-5 (NKJV) - "Though an army may encamp against me, My heart shall not fear; Though war may rise against me, In this I will be confident. One thing I have desired of the LORD, That will I seek: That I may dwell in the house of the LORD All the days of my life, To behold the beauty of the LORD, And to inquire in His temple. For in the time of trouble He shall hide me in His pavilion; In the secret place of His tabernacle He shall hide me; He shall set me high upon a rock."

I don't think you need to worry about a gator army attacking you. That is not what this verse is for. :smiley: This verse is to remind us what the psalmist's true heart desire was, even in the worst of times. _"That I may dwell in the house of the LORD all the days of my life, to behold the beauty of the LORD, .."_

Let us learn to _hide ourselves in God by faith in Christ._ It is the only true and sure defense anyone has. Alright, let's get to gators!

## Introducing Recky, Plecky, and Blecky

_[Picture coming soon: Recky, Plecky, and Blecky]_
<!-- image pending John's OK: ../static/images/recky,%20plecky,%20blecky.png -->

These are the gator king's baddies! Recky (red), Plecky (purple) and Blecky (blue) are out to stop you from reaching the gator king and trying to take the crown. Here are their stats.

## Recky 

_[Picture coming soon: Recky]_
<!-- image pending John's OK: ../static/images/recky.png -->

Recky only takes one shot to remove from the screen. He is worth 50 pts to remove from the screen. He is also worth 10 points if you hit him with a fireball. This makes him worth a total of 60 points. 

Recky is like the pawn on the chess board, he is the first one in line. Recky is rather reckless. No one knows for sure if his name comes from being reckless or being red, or perhaps both! Watch out! He can still take one of your lives if he touches you.

## Plecky

_[Picture coming soon: Plecky]_
<!-- image pending John's OK: ../static/images/plecky.png -->

Plecky takes two shots to remove from the screen. One shot turns him into a Recky, and that hit is worth 20 points. Then one more shot removes him from the screen. That last shot is worth 10 points for the hit, plus 100 points for taking out a gator that started the stage as a Plecky. This makes him worth a total of 130 points. No one knows for sure, but rumor has it that Plecky's goal in life is to become a back-end web developer. He is just doing the _evil baddy_ thing right now to pay the rent.

## Blecky

_[Picture coming soon: Blecky]_
<!-- image pending John's OK: ../static/images/blecky.png -->

Blecky is not to be messed with. He takes a total of three shots to remove from the screen. One shot turns him into a Plecky (30 points), then another into a Recky (20 points), and then finally one more to remove him altogether (10 points, plus 150 points for taking out a gator that started as a Blecky). That makes him a grand total of 210 points. Blecky's one and only mission in life is to make sure you do not succeed! Watch out for Blecky!

## Fleet formation and motion

The gator fleet is vertically aligned on the right hand side of the screen. Reckys are first in line, Pleckys are next, and then the most powerful Bleckys take up the rear. There are three column numbers where each type of baddie is assigned.

## Make a plan

Here is a rough outline of the type of steps we need to take to get our fleet drawn to the screen.

1. Create an `Enemy` class where we can load our gator images and rectangles.
2. Assign each enemy a color, and a points value, and a number of hits to remove from the screen.
3. Find the width and height of each enemy gator image and make that the enemy gator's hit box.
4. Once we know the baddy height we can calculate roughly how many baddies can fit on the screen vertically. We want to space them out a little vertically and horizontally, so that they can move. We will need to take into account that we have a panel at the top for points and for showing our hero's lives, and a smaller sub-panel at the bottom to display the level number.
5. The fleet moves together as it advances. First it moves down, then hits the border, steps forward a certain amount and then begins to move upward until it hits that border. It steps forward again and changes direction. This process continues until all baddies are removed, or they have touched the hero, or touched the left-hand border of the screen.
6. Baddy gators will also randomly open their mouths in a menacing way, so we will have to create some type of random generation to flip the animation from mouth closed to mouth open and back again.
7. Recky is the only one who disappears in one hit. Plecky turns into a Recky when hit once, and Blecky turns into a Plecky, and then a Recky, so we will need to code for this as well.

_[Picture coming soon: Fleet Formation]_
<!-- image pending John's OK: ../static/images/gator_fleet.png -->

## Enemy spritesheet

Here is what the enemy gator spritesheet looks like. It is arranged in rows and columns. Remember those from the gator and fireball spritesheets? Once you have the zero counting system down, then loading them from the spritesheet makes it a piece of cake! The pink (magenta) color is our alpha color. This is the color we ignore to establish transparency around the enemy gator.

Each **row** is one kind of gator: row 0 is Recky (red), row 1 is Plecky (purple), and row 2 is Blecky (blue). Each **column** is one frame: column 0 has the mouth closed and column 1 has the mouth open. Every frame is 32 pixels wide and 23 pixels tall.

![Enemy Gator Spritesheet](../project%201/end_of_lesson_one_results/images/enemy_gator.png)

_enemy sprite sheet_

## Scaffolding the enemy class

We will code most of our `Enemy` class in the next lesson, but let's set up a nice scaffold for it here!

Create an `enemy.py` file in your `project_1` folder, and add in the following imports.

<!-- image pending John's OK: ../static/images/enemy.py.png -->

```python
# project_1/enemy.py
# ALL IMPORTS ARE NEW!
import os
import pygame
from pygame.sprite import Sprite
from stopwatch import StopWatch

from random import choice
from random import randint
```

Next, let's define the class with our scaffolded methods.

```python
# project_1/enemy.py
# --snip-- below the imports
# The code block below is all NEW!

class Enemy(Sprite):
    # A representation of an enemy
    def __init__(self, game_instance, gator_level=None):
        pass

    def load_frames(self):
        pass

    def get_kill_score(self):
        pass

    def get_hit_score(self):
        pass

    def is_hit(self):
        pass

    def _check_edges(self):
        pass

    def get_image(self, col_x, row_y, width, height, scale, color):
        pass

    def set_position(self, x, y):
        pass

    def update(self):
        pass

    def blitme(self):
        pass
```

Ok! Looks great! We are now ready for the next lesson where we will give our gator fleet some logic to live by! :smiley:

## Lesson Checkpoint

Before you move on to Lesson 5, make sure:

- [ ] You can name each baddie, how many hits he takes, and how many points he is worth.
- [ ] `enemy.py` sits right inside `project_1` and contains the scaffold above.
- [ ] The game still runs exactly as it did at the end of Lesson 3. (We have not connected `enemy.py` to the game yet, so nothing new shows up.)

## Common Mistakes

> [!WARNING]
> **Common Mistakes (and how to fix them)**
>
> * **`IndentationError: expected an indented block`.** Every scaffold method needs its `pass` line, indented under the `def`.
> * **`ModuleNotFoundError: No module named 'stopwatch'` when you run `enemy.py`.** Run `main.py`, not `enemy.py`. And make sure `stopwatch.py` from Lesson 3 is in `project_1`.
> * **You named the file `Enemy.py` or `enemy .py`.** It must be exactly `enemy.py`, all lowercase, with no spaces.

## Beyond Python

Here are some Game AI book suggestions.

**AI Game Programming Wisdom (Game Development Series)**
by Steve Rabin (Author)

ISBN-10: 1584500778, ISBN-13: 978-1584500773

This text will introduce you to how AI experts create intelligent game objects and characters.

**AI Techniques for Game Programming (The Premier Press Game Development Series)**
by Mat Buckland (Author)

ISBN-10: 193184108X, ISBN-13: 978-1931841085

This text takes difficult topics of genetic algorithms and neural networks and explains them in plain English.

## Challenge

In this game, we are not going to develop what the final bad guy looks like. We are just going to cover the basics of enemy design, game play, and scoring. 

In your mind / imagination, what does the gator king look like? Can you use an image editor to create a rough draft of what you think he might look like? It is totally up to you if you want to incorporate him into the game.

## Summary

In this lesson we learned,

* Our plan for enemy formation.
* Enemy fleet behavior.
* Leveling and point values of each enemy.
* The arrangement of our enemies in the enemy spritesheet.
* Scaffolding for the `Enemy` class.

**Projected Lesson Read Time: Relative to each student.**

&#169; 2025 LogosTeach - All Rights Reserved
