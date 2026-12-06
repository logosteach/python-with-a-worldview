---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-12-06
chapter_number: 10
lesson_number: 7
lesson_title: Mouthy Gators
---

# Mouthy Gators

> [!NOTE]
> **Note:** Make sure to try each of these code snippets below on your own. Don't just read. Do! You will learn more from typing the code and making mistakes along the way than you will from just reading.

> [!IMPORTANT]
> **Updated Lesson (December 2026).** This online version of the lesson replaces the printed textbook version. Every step was re-tested with **Python 3.13** and **pygame-ce 2.5** (2.5.8), the Community Edition of Pygame. If the textbook and this page disagree, follow this page.

## Lesson Outline

- [Mouthy Gators](#mouthy-gators)
  - [Lesson Outline](#lesson-outline)
  - [Introduction](#introduction)
  - [Generating a random number](#generating-a-random-number)
  - [The enemy roars](#the-enemy-roars)
  - [Lesson Checkpoint](#lesson-checkpoint)
  - [Common Mistakes](#common-mistakes)
  - [Beyond Python](#beyond-python)
  - [Challenge](#challenge)
  - [Summary](#summary)

## Introduction

1 Peter 5:8 (NKJV) - "Be sober, be vigilant; because your adversary the devil walks about like a roaring lion, seeking whom he may devour."

Do you know why the enemy walks about like a roaring lion? It is because he has no rest. You can see this even in the opening of the book of Job. 

Job 1:6-7 (NKJV) - "Now there was a day when the sons of God came to present themselves before the LORD, and Satan also came among them. And the LORD said to Satan, 'From where do you come?' So Satan answered the LORD and said, 'From going to and fro on the earth, and from walking back and forth on it.'"

The difference between our enemy and the church is that Christ has given rest to His people. Our position and adoption before God is sure. We are at peace with God. Christ has given us rest. - Matthew 11:28, Romans 5:1

In this lesson we are going to create a restless enemy fleet that also _roars_ at our hero while it approaches. Let's get started!

## Generating a random number

We do not want the entire fleet to open and close its mouth in perfect unison. That might be distracting to the player. Instead, we want a random collection of gators on the screen to look as if they are independently _roaring_ at our hero. Some will have their mouths open, others will have their mouths closed. 

## The enemy roars

To accomplish this we will go into our `Enemy` class's `update()` method and add in the ability to generate a random number. If the number generated fits a specific target then the gator will open its mouth. Otherwise, the gator's mouth is closed.

<!-- image pending John's OK: ../static/images/enemy.py.png -->

```python
# project_1/enemy.py
# --snip--
    def update(self):
        # Update the enemies position and state on the screen.
        self.y += self.settings.fleet_direction * self.settings.enemy_vert_speed
        self.rect.y = int(self.y)

        self.current_frame += 1 # NEW !

        # If the gator is not dead.
        if self.level > self.DEAD: # NEW !
            # don't let the index go beyond the length of the key_frames list.
            if (self.current_frame % len(self.key_frames) == 0): # NEW !
                self.current_frame = 0 # NEW !

                # 10% chance of opening the mouth.
                # randint(1, 10) picks one of 10 numbers: 1, 2, ... 10.
                random_number = randint(1, 10) # NEW !

                if random_number == self.settings.mouth_open_index: # NEW !
                    self.key_frames = self.key_frames_mouth_opened # NEW !
                else: # NEW !
                    self.key_frames = self.key_frames_mouth_closed # NEW !
```

Why `randint(1, 10)` and not `randint(0, 10)`? Python's `randint()` _includes_ both end numbers, so `randint(0, 10)` picks from 11 numbers, and that would be about a 9% chance. `randint(1, 10)` picks from exactly 10 numbers, and since `mouth_open_index` is `5`, one of those ten numbers opens the mouth. That is our 10%.

In this update we are using the length of the `key_frames` list to prolong the time interval the gator mouth is open. This is another way to control the animation without using the `StopWatch` instance.

_[Picture coming soon: Roaring Gators]_
<!-- image pending John's OK: ../static/images/mouthy%20mouthy%20gators.png -->

_"Hear me roar!"_

## Lesson Checkpoint

Before you move on to Lesson 8, make sure:

- [ ] A few gators at a time open their mouths for a moment, at random, while the fleet moves.
- [ ] The fleet does not all open and close in perfect unison.
- [ ] Everything from Lesson 6 still works.

## Common Mistakes

> [!WARNING]
> **Common Mistakes (and how to fix them)**
>
> * **`NameError: name 'randint' is not defined`.** Check for `from random import randint` at the top of `enemy.py` (we added it in Lesson 4).
> * **`IndexError: list index out of range` in `blitme()`.** The `if (self.current_frame % len(self.key_frames) == 0):` check is missing, or it is not inside `update()`.
> * **No gator ever opens his mouth.** `mouth_open_index` in `settings.py` must be a number between `1` and `10`, and both key frame lists must be 12 numbers long (12 zeros and 12 ones).
> * **The mouths flicker very fast.** You set `self.key_frames` every frame instead of only when `current_frame` wraps back to `0`. Check your indentation.

## Beyond Python

_[Picture coming soon: Move the Turtle]_
<!-- image pending John's OK: ../static/images/ap_move_the_turtle_1.png -->

In the image above the turtle icon is controlled by a turtle instance named `turtle`. This instance has the following behaviors.

1. `.can_move_forward()` returns a boolean.
2. `.move_forward()` performs the action of moving forward.
3. `.change_direction()` flips the turtle in the opposite direction.

What would a block of Python code look like that would make the turtle icon move right to the end, then turn and move left to the end and so forth in an infinite loop?

## Challenge

Can you make the enemy gator shake up and down when it opens its mouth to roar at our hero? Can you add in a very short audio effect (a roar sound) when the gator roars? 

Do you have a microphone on your computer where you can record sound? If so, then you can even make your own sound effects with an open source program named Audacity.

[Audacity Download](https://www.audacityteam.org/download/)

## Summary

In this lesson we modified the `update()` method in our `Enemy` class to randomly give our enemy gator a 10% chance of opening its mouth and a 90% chance of closing its mouth. The logic in the `update()` method will only run once all the frames in the `key_frames` attribute have been animated, thus slowing down the animation without using an instance of `StopWatch`.

**Projected Lesson Read Time: Relative to the student.**

&#169; 2025 LogosTeach - All Rights Reserved
