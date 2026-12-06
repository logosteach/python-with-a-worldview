---
title: Python with a Worldview
subtitle: Learn programming in Python while focusing on Christ
author: John C. Partridge
lang: en
edition: 1st
date: 2025-04-20
revised: 2026-12-06
chapter_number: 10
lesson_number: 0
lesson_title: Creating a Video Game with Pygame
---

<h1 class="chp-h1">
    Chapter 10
</h1>

<h2 class="chp-h2">
    Creating a Video Game with Pygame
</h2>

<h3 class="chp-h3">Our Goals</h3>
<p>
In this chapter, you'll dive into the essentials of creating a dynamic 2D game using Pygame. You'll start by installing Pygame (the <strong>Community Edition</strong>, <code>pygame-ce</code>) and setting up a 320x240 game surface, scaled up by a factor of 3 for better visibility. You'll learn to load and draw sprites using bitmap or PNG files, bringing your game world to life. Through keyboard controls, you'll move sprites across the screen and fire projectiles with the space bar to take down enemy sprites. You'll implement a scoring system to track both the current score and high score, saving the high score to a text file for persistence. By working with multiple Python class files, you'll organize your code effectively, ensuring seamless interaction between game components. By the end, you'll have a fully functional sprite shooter game, ready for further customization.
</p>

<div class="prayer">
"Precious Father in heaven. Thank You that learning can be fun! Thank You for the times in which we live. Please bless my reader and give them the patience and motivation they will need to reach the finish line of this project. When it is all said and done, may the effort that is put forward bring You glory. In Jesus' name. The name You love. Amen."
</div>

## What You Need

> [!IMPORTANT]
> **These online lessons replace Chapter 10 (the Gator Invader project) of the printed first edition.** They were updated and re-tested in December 2026. If the textbook and these pages disagree, follow these pages.

| Tool | Version used in these lessons |
| --- | --- |
| Python | **3.13** |
| Pygame | **pygame-ce 2.5** (the Community Edition, 2.5.8 at the time of writing) |
| Editor | VS Code |
| Font | Press Start 2P (free, from Google Fonts) |

Everything in this chapter is free.

Commands are given for both **Windows (PowerShell)** and **macOS (Terminal)** wherever they are different.

### What is the "Community Edition"?

`pygame-ce` is the version of Pygame that most of the Pygame community now works on. It is free and open source, it gets regular updates and bug fixes, and it supports the newest versions of Python. Here is the best part: **your code does not change.** You still type `import pygame` at the top of your files. The only difference is the name you use when you install it: `pip install pygame-ce`.

## The Lessons

Do the lessons **in order**. Each one starts exactly where the previous one ended.

1. [Getting Started](001_getting_started.md): install pygame-ce, open the game window, and draw our hero.
2. [Motion and Setting Boundaries](002_motion_and_setting_boundaries.md): move the gator with the arrow keys and keep him in his part of the swamp.
3. [Great Balls of Fire!](003_great_balls_of_fire.md): animated fireballs and a gator that opens his mouth to shoot them.
4. [Meet the Fleet](004_meet_the_fleet.md): Recky, Plecky, and Blecky, and the plan for the enemy fleet.
5. [Loading the Fleet](005_loading_the_fleet.md): build the `Enemy` class and fill the right side of the screen with baddies.
6. [Fleet Motion and Collisions](006_fleet_motion_and_collisions.md): the fleet bounces, advances, and gets knocked out by fireballs.
7. [Mouthy Gators](007_mouthy_gators.md): random roaring animation for the fleet.
8. [Time To Keep Score](008_keeping_score.md): score, high score, level number, and lives.
9. [Press Play](009_press_play.md): a Play button and a real "game over."

The finished files for the first three lessons are in the [project 1 folder](../project%201/) if you need to compare your code with ours.

<p>Let's get started!</p>

&#169; 2025 LogosTeach - All Rights Reserved
