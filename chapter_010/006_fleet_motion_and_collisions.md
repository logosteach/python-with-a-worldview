---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-12-06
chapter_number: 10
lesson_number: 6
lesson_title: Fleet Motion and Collisions
---

# Fleet Motion and Collisions

> [!NOTE]
> **Note:** Make sure to try each of these code snippets below on your own. Don't just read. Do! You will learn more from typing the code and making mistakes along the way than you will from just reading.

> [!IMPORTANT]
> **Updated Lesson (December 2026).** This online version of the lesson replaces the printed textbook version. Every step was re-tested with **Python 3.13** and **pygame-ce 2.5** (2.5.8), the Community Edition of Pygame. If the textbook and this page disagree, follow this page.

## Lesson Outline

- [Fleet Motion and Collisions](#fleet-motion-and-collisions)
  - [Lesson Outline](#lesson-outline)
  - [Introduction](#introduction)
  - [Establish primitive motion](#establish-primitive-motion)
  - [Forward and March!](#forward-and-march)
  - [Some reset methods](#some-reset-methods)
  - [Hitting the left boundary](#hitting-the-left-boundary)
  - [Fireball and enemy collisions](#fireball-and-enemy-collisions)
  - [Wiping out the fleet](#wiping-out-the-fleet)
  - [Gator and enemy collisions](#gator-and-enemy-collisions)
  - [Lesson Checkpoint](#lesson-checkpoint)
  - [Common Mistakes](#common-mistakes)
  - [Beyond Python](#beyond-python)
    - [New ideas for enemy AI](#new-ideas-for-enemy-ai)
  - [Challenge](#challenge)
  - [Summary](#summary)

## Introduction

Acts 17:28 (NKJV) - "for in Him we live and move and have our being, as also some of your own poets have said, 'For we are also His offspring.'"

In this verse we find Paul addressing the people in the midst of the Areopagus. He first approaches them through their own understanding of creation and their devotion to a god they do not know.

Do we really understand just how mighty and in control our God is? In Him we have our being, our very essence. In other words, existence itself depends upon God. God depends upon nothing to exist, for He Himself is necessary existence. This is why the question: _"Who created God?"_ makes no sense from a biblical standpoint. Unlike the Lord, however, our gator fleet has nothing on its own that we do not plan and then implement.

In this lesson, we are going to get our enemy fleet moving. It's all planned out, now it's time to work the plan! Let's get started.

## Establish primitive motion

Let's get the fleet moving without worrying about boundaries. The setting of `fleet_direction` in the `settings.py` file controls the direction of the fleet. `1` means that the fleet will move downward in the positive y direction, and `-1` means that the fleet will move upwards in the negative y direction. _Very different from what you learned in math class._ :smiley:

```python
# project_1/enemy.py
# --snip-- replace the `pass` in update()
    def update(self):
        # Update the enemies position and state on the screen.
        self.y += self.settings.fleet_direction * self.settings.enemy_vert_speed # NEW
        self.rect.y = int(self.y) # NEW
```

Next, move over to `main.py` and add in the following changes into the `update()` method.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
# --snip--
    def update(self):
        """Controls the updating of screen items, such as coordinates
        and other properties that need to be updated each time a new
        frame is ready to be drawn."""
        self.gator.update()
        for enemy in self.enemies.copy(): # NEW
            enemy.update() # NEW

        self.fireballs.update()
# --snip--
```

Save :floppy_disk: all your work and then run the `main.py` file. The entire fleet should now be moving downwards and off the screen.

_[Picture coming soon: Gators Moving Off Screen]_
<!-- image pending John's OK: ../static/images/gator_fleet_moving_down.png -->

_"Hey! Where are you guys going?"_

<!-- image pending John's OK: ../static/images/enemy.py.png -->

Next, we are going to get them to _bounce_ up and down on the screen like a rubber ball. Find the `_check_edges()` method in `enemy.py`.

```python
# project_1/enemy.py
# This method implementation is NEW! Replace the `pass`.
    def _check_edges(self):
        if self.y < self.top_boundary:
            return True
        elif self.y + self.height > self.bottom_boundary:
            return True
        else:
            return False
```

Next, we are going to control the fleet motion in the `main.py` file and change the fleet direction there. This way, we will not have to do anything further to our `update()` method in the `enemy.py` file.

Let's create two new methods in `main.py` in the `Game` class named, `_check_fleet_boundary_collision_event()` and `_change_fleet_direction()`.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
# These methods are NEW additions!

    def _check_fleet_boundary_collision_event(self):
        for enemy in self.enemies:
            if enemy._check_edges():
                return True
        return False

    def _change_fleet_direction(self):
        # flip the fleet direction.
        self.settings.fleet_direction *= -1
```

To get this working, we now go to our `_check_events()` method and add in the following lines of code.

```python
# project_1/main.py
# --snip--
    def _check_events(self):
        # Respond to the keyboard and the mouse.
        for event in pygame.event.get():
            # --snip--

        # The if statement below is at the same indentation level
        # as the for loop. Not IN the for loop.
        if not self.pause:
            self.remove_off_screen_fireballs()

            if self._check_fleet_boundary_collision_event(): # NEW !
                self._change_fleet_direction() # NEW !
```

Save :floppy_disk: all your work and run the game. You should now see your gator fleet bouncing up and down on the screen.

## Forward and March!

Next, we get the fleet to move forward. To do this, we are going to create another method in `main.py`, it is called: `_advance_fleet_forwards()`

This new method will handle the actual horizontal motion of moving forwards. This part is a bit of a _hack_ since it is preferable to handle all updating inside the `enemy.update()` method itself, but I am going to leave that to the student to repair for themselves if they so choose.

```python
# project_1/main.py
# Another method to add to the game class.
    def _advance_fleet_forwards(self):
        for enemy in self.enemies:
            enemy.x -= self.settings.enemy_horiz_speed
            enemy.rect.x = int(enemy.x)
```

Next, we proceed to the `_check_events()` method in `main.py` and apply the following logic.

```python
# project_1/main.py
# --snip-- inside _check_events()
        if not self.pause:
            self.remove_off_screen_fireballs()

            if self._check_fleet_boundary_collision_event():
                self._change_fleet_direction()
                self._advance_fleet_forwards() # NEW !
```

Save :floppy_disk: all your work and run the game. You should now have an enemy gator fleet that is slowly proceeding towards our hero.

_[Picture coming soon: Fleet Moving Forward]_
<!-- image pending John's OK: ../static/images/fleet_moving_forward.png -->

## Some reset methods

What if one of the enemy gators hits the left boundary? In this type of a situation, we will want to reset the position of the fleet and our hero. Eventually, we will take away one of the hero's lives, but we are not there yet.

Let's create a series of `reset` methods in `main.py`. These reset methods will reset the hero position, empty the fireballs to zero, and reset the enemy fleet. Finally, we will have a `reset_stage()` method that utilizes all of these reset methods.

```python
# project_1/main.py
# Add these NEW methods into your Game class.
    def reset_stage(self):
        # resets the game screen for the beginning of
        # gameplay.
        self.reset_hero()
        self.reset_fireballs()
        self.reset_fleet()

    def reset_hero(self):
        # Reset the hero to his beginning position.
        self.gator.rect.y = self.surface.get_height() // 2
        self.gator.y = float(self.gator.rect.y)
        self.gator.rect.x = self.settings.left_boundary
        self.gator.x = float(self.gator.rect.x)

    def reset_fleet(self):
        # Reset the fleet to its beginning position.
        self.enemies.empty()
        self.create_enemy_fleet()

    def reset_fireballs(self):
        # Empty out all fireballs.
        self.fireballs.empty()
        # The fireball counter must go back to zero, too!
        self.number_of_fireballs = 0
```

Next, we are going to replace the `create_enemy_fleet()` call in the init method with our new and improved `reset_stage()` method.

```python
# project_1/main.py
# --snip-- at the end of __init__()
        # Game Clock
        self.clock = pygame.time.Clock()

        # Create the Baddie Fleet!
        self.reset_stage() # NEW! (this replaces self.create_enemy_fleet())
```

Now to test and make sure that everything works the way we want it to, we are going to set the `2` key on the keyboard such that when we press it, it resets everything for us. Go to your `_check_key_down_events()` method and add in the following lines.

```python
# project_1/main.py
# --snip-- inside _check_key_down_events()
        # Toggle the Guidelines
        elif event.key == pygame.K_1:
            self.toggle_guides = not self.toggle_guides

        # Manually reset the stage.
        elif event.key == pygame.K_2: # NEW !
            self.reset_stage() # NEW !
```

Save :floppy_disk: all your work and run the game. Each time you press the `2` key on the keyboard everything should return to its original position.

## Hitting the left boundary

Now we are ready to code for when an enemy gator hits the left boundary. All we need to do is one check and if the result is true, then reset the stage.

We now acknowledge that our `_check_edges()` method in our `Enemy` class is not descriptive enough. We have both top and bottom boundaries as well as the left boundary to check. Therefore, we are going to do some renaming.

***Rename*** the `_check_edges()` method to `_check_top_and_bottom_edges()`. The code inside this method does not need to change. (We will update the place in `main.py` that calls it in just a moment.)

Now add a new method beneath this one named `_check_left_edge()`

<!-- image pending John's OK: ../static/images/enemy.py.png -->

```python
# project_1/enemy.py
# NEW Method!
    def _check_left_edge(self):
        if self.x < self.left_boundary:
            return True
        else:
            return False
```

Now return to the `main.py` file and go into the body of your `_check_fleet_boundary_collision_event()` method. Add in the following changes.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
# --snip--
    def _check_fleet_boundary_collision_event(self):
        for enemy in self.enemies:
            if enemy._check_top_and_bottom_edges(): # NEW!
                return True
            elif enemy._check_left_edge(): # NEW!
                self.reset_stage() # NEW!
                return False # NEW! The fleet is brand new. Stop checking.
        return False
```

If you want to increase the `enemy_horiz_speed` in the `settings.py` file temporarily for testing that would be fine. Save :floppy_disk: all your work and test your game. You should now see the entire game, our hero, and all fireballs reset the moment any enemy in the fleet hits the left hand boundary.

## Fireball and enemy collisions

Now it is time to remove our enemies when they get hit with a fireball. If you open the `settings.py` file and scroll down, you will see the following settings (in a slightly different order).

```python
# project_1/settings.py
# --snip-- Nothing NEW here. Just look.
        self.ENEMY_RED = 0
        self.ENEMY_PURPLE = 1
        self.ENEMY_BLUE = 2
        self.ENEMY_DEAD = -1
# --snip--
```

We will use these settings to enforce _demotion_ when an enemy is hit and removal of that enemy when the level reaches `ENEMY_DEAD`. The numbers are in sequence for a reason.

First, let's go to our `enemy.py` file and create a `demote()` method. This will decrease the enemy level by one each time the enemy gator is hit. Next, we add to the `is_hit()` method by running the `demote()` method.

<!-- image pending John's OK: ../static/images/enemy.py.png -->

```python
# project_1/enemy.py
# NEW demote() method
    def demote(self):
        if self.level > self.DEAD:
            self.level -= 1
            # We need to reload the image frames for
            # a demoted enemy gator (but a DEAD gator has no row
            # on the spritesheet, so we skip that one).
            if self.level > self.DEAD:
                self.frames = self.load_frames()

    # Modified is_hit(). Replace the `pass`.
    def is_hit(self):
        self.demote() # NEW !
```

Next, we turn our attention to the `main.py` file and create a new `_check_enemy_hit_by_fire_ball()` method. (Watch the spelling: `fire_ball` with an underscore. We will use this exact name again in Lesson 8.) It has the following implementation.

<!-- image pending John's OK: ../static/images/main.py_small.png -->

```python
# project_1/main.py
# NEW method!
    def _check_enemy_hit_by_fire_ball(self):
        for fireball in self.fireballs.copy():
            collided_enemy = pygame.sprite.spritecollideany(
                fireball, self.enemies
            )

            if collided_enemy:
                self.fireballs.remove(fireball)
                self.number_of_fireballs -= 1
                self.number_of_fireballs = max(0, self.number_of_fireballs)

                # Remove the dead ones.
                collided_enemy.is_hit()
                if collided_enemy.level == collided_enemy.DEAD:
                    self.enemies.remove(collided_enemy)
```

Finally we need to go to our `_check_events()` method and call this method we just created.

```python
# project_1/main.py
# --snip-- inside _check_events()
        if not self.pause:
            self.remove_off_screen_fireballs()
            self._check_enemy_hit_by_fire_ball() # NEW !

            if self._check_fleet_boundary_collision_event():
                self._change_fleet_direction()
                self._advance_fleet_forwards()
# --snip--
```

Save :floppy_disk: and run your game. Each time you hit an enemy gator, the gator is demoted. Once you hit a Recky, the gator should disappear from the screen.

_[Picture coming soon: What A Blast!]_
<!-- image pending John's OK: ../static/images/what_a_blast.png -->

_"Oh yeah! That's what I'm talking about!"_

## Wiping out the fleet

When we wipe out the fleet, we reset the stage. Eventually we will also increase the level number and the game difficulty. In `main.py` let's create another method named `_check_if_fleet_destroyed()`

```python
# project_1/main.py
# NEW method!
    def _check_if_fleet_destroyed(self):
        # If the fleet is destroyed, move to the next level.
        if not self.enemies:
            self.reset_stage()
```

Now we add in our check method to our `_check_events()` method like so.

```python
# project_1/main.py
# --snip-- inside _check_events()
        if not self.pause:
            self.remove_off_screen_fireballs()
            self._check_enemy_hit_by_fire_ball()
            self._check_if_fleet_destroyed() # NEW !
```

Save :floppy_disk: and run your game. Try to wipe out the fleet and see what happens.

## Gator and enemy collisions
Now it is time to give ourselves a handicap. Up until now, nothing could harm us. Now, however, we want to reset the stage if our hero is hit.

```python
# project_1/main.py
# NEW Method!
    def _check_hero_enemy_collisions(self):
        a_collision = pygame.sprite.spritecollideany(
            self.gator, self.enemies
        )

        if a_collision:
            self.reset_stage()
```

Now add in this new check method to your `_check_events()` method.

```python
# project_1/main.py
# --snip-- inside _check_events()
            self._check_if_fleet_destroyed()
            self._check_hero_enemy_collisions() # NEW !
            if self._check_fleet_boundary_collision_event():
                self._change_fleet_direction()
                self._advance_fleet_forwards()
# --snip--
```

Save :floppy_disk: and run your game. Let an enemy in the fleet come into contact with your hero and you should see the stage reset.

## Lesson Checkpoint

Before you move on to Lesson 7, make sure **all** of these work:

- [ ] The fleet bounces down and up between the top panel and the bottom guide line, and creeps one step closer to our hero each time it touches.
- [ ] A fireball that hits Recky removes him. A fireball that hits Plecky turns him into Recky. A fireball that hits Blecky turns him into Plecky.
- [ ] The fireball disappears when it hits a baddie (it does not fly through the fleet).
- [ ] When a baddie touches our hero, or reaches the left guide line, everything resets.
- [ ] Wiping out the whole fleet brings a brand new fleet.
- [ ] Pressing `2` resets the stage, and you can still shoot 5 fireballs right afterward.

## Common Mistakes

> [!WARNING]
> **Common Mistakes (and how to fix them)**
>
> * **`AttributeError: 'Enemy' object has no attribute '_check_edges'`.** You renamed the method in `enemy.py` but `main.py` still calls the old name. Use `_check_top_and_bottom_edges()` in both places.
> * **The fleet slides off the bottom of the screen.** `_change_fleet_direction()` is not being called, or the boundary check is inside the `for event in ...` loop instead of after it.
> * **The fleet shakes in place and never bounces back.** Check the `>` and `<` signs in `_check_top_and_bottom_edges()`, and that `fleet_direction` is multiplied by `-1` (not set to `-1`).
> * **After pressing `2`, you can only shoot a few fireballs (or none).** Add `self.number_of_fireballs = 0` to `reset_fireballs()`.
> * **`NameError: name 'reset_stage' is not defined`.** Inside the class you must call it `self.reset_stage()`.
> * **Fireballs pass right through the gators.** `self._check_enemy_hit_by_fire_ball()` is not called in `_check_events()`, or it is spelled differently in the two places.
> * **`IndexError` or a blank gator after the last hit.** Use the `demote()` from this lesson. It does not try to load frames for a `DEAD` gator.

## Beyond Python

### New ideas for enemy AI

What are some new attack modes that we could create for our enemy gators? Here, I will give a suggestion of a new attack mode with some explanation of how the attack mode might work, but I will not give any code for implementing the idea.

Let's say we give our enemy gators the ability to know if there is another enemy gator in front of them or not. 

_[Picture coming soon: New Enemy Attack Strategy]_
<!-- image pending John's OK: ../static/images/chp_10_new%20enemy%20attack%20strategy%201.png -->

Once we have this mechanism encoded into our enemy fleet, what will we do with it? Let's give any enemy gator that has no other gator in front of it the ability to charge out of the fleet and attack our hero. We don't want every single gator to have this ability or else the entire front row of Reckys from the beginning of the stage would rush our hero. Let's give them a random chance of charging our hero.

_[Picture coming soon: Attack Strategy 2]_
<!-- image pending John's OK: ../static/images/chp_10%20new%20enemy%20attack%20strategy%202.png -->

## Challenge

**Challenge 1:** Can you code the collision logic so that if the fleet touches the left hand boundary, then instead of resetting the level, the fleet changes direction and begins to proceed towards the right hand boundary?

**Challenge 2:** Alter the fleet motion logic so that the fleet drops down once and then rises to the top boundary before advancing forward. You can increase the vertical speed a little so that this does not slow down the game to a crawl.

**Challenge 3:** Can you alter the collision logic so that if a Recky dies, a new Plecky or Blecky appears at the right hand side of the screen? This should only happen once or the level would never end.

## Summary

In this lesson we learned that..

* Boundary settings can be pre-determined in the settings file.
* Motion can be established in stages. Begin with a very primitive motion first, and then progress in stages. You do not always need to code the end result you want from the very beginning. Take baby steps!
* Checking for boundary collisions is relevant for this game.
* Reset methods are a good idea when you want to refresh the game or a given level.
* `pygame.sprite` provides several very useful collision detection methods.
* A `Group` object has a nice `remove()` method to remove a specific `Sprite` from the group list.

**Projected Lesson Read Time: Relative to the student.**

&#169; 2025 LogosTeach - All Rights Reserved
