# Chapter 10: Creating a Video Game with Pygame (Gator Invader)

*Python with a Worldview*, Edition 1. Updated online lessons, December 2026.

> [!IMPORTANT]
> **Students: use these lessons instead of the Gator Invader chapter in the printed textbook.** They fix errors in the printed chapter and were re-tested step by step with **Python 3.13** and **pygame-ce 2.5** (2.5.8), the Community Edition of Pygame.

Start here: **[Chapter Introduction](000_chapter_introduction.md)**

| Lesson | Title | You will build |
| --- | --- | --- |
| 1 | [Getting Started](001_getting_started.md) | Install pygame-ce, the game window, settings, and our gator hero |
| 2 | [Motion and Setting Boundaries](002_motion_and_setting_boundaries.md) | Arrow-key movement, boundaries, and guide lines |
| 3 | [Great Balls Of Fire!](003_great_balls_of_fire.md) | Animated fireballs, a stopwatch, and a mouthy hero |
| 4 | [Meet the Fleet](004_meet_the_fleet.md) | Recky, Plecky, Blecky, and the `Enemy` scaffold |
| 5 | [Loading the Fleet](005_loading_the_fleet.md) | Three columns of baddies on the right side of the screen |
| 6 | [Fleet Motion and Collisions](006_fleet_motion_and_collisions.md) | A bouncing, advancing fleet, fireball hits, and resets |
| 7 | [Mouthy Gators](007_mouthy_gators.md) | Random roaring animation |
| 8 | [Time To Keep Score](008_keeping_score.md) | Score, saved high score, level number, and lives |
| 9 | [Press Play](009_press_play.md) | A Play button and a real "game over" |

## Other Project 1 files

The [project 1](../project%201/) folder holds the files that go with these lessons:

* [Project One Journal](../project%201/Project_One_Journal.md) and its [instructions](../project%201/Instructions_for_Project_One_Journal.md)
* [End of Lesson One results](../project%201/end_of_lesson_one_results/) (also where you download `gator.png`, `fireball.png`, and `enemy_gator.png`)
* [End of Lesson Two results](../project%201/end_of_lesson_two_results/) (also where you download `game_tool_settings.py` and `guide.py`)
* [End of Lesson Three results](../project%201/end_of_lesson_three_results/)

## Biggest changes from the printed textbook

* **pygame-ce (Community Edition) instead of pygame.** Install with `pip install pygame-ce` (uninstall plain `pygame` first, because the two cannot live together). Your code still says `import pygame`.
* One version set (Python 3.13, pygame-ce 2.5), a virtual environment for the project, and exact commands for Windows and macOS.
* `Settings()` no longer opens the game window. Only `main.py` does.
* Code that would not run as printed is fixed: missing colons, lines split without parentheses in `create_enemy_fleet()`, mixed-up indentation, `number_of_fire_balls` vs. `number_of_fireballs`, and a commented-out `pygame.display.flip()`.
* Resetting the stage now also resets the fireball counter, so you never get "stuck" with fewer fireballs.
* Scoring now matches the descriptions of Recky (60), Plecky (130), and Blecky (210): hit points are counted _before_ a baddie is demoted.
* A baddie reaching the left boundary now costs a life, just like a baddie touching our hero.
* Hits and collisions are only checked while a game is being played, and the high score is also saved at "game over."
* The arcade font goes in a `fonts` folder inside the project, so nothing has to be installed on the computer.
* The high score file no longer crashes the game if it is missing or empty.
* Every code block starts with the file it belongs in (for example `# project_1/main.py`), and each lesson now has a **Lesson Checkpoint** and a **Common Mistakes** box.

&#169; 2025 LogosTeach - All Rights Reserved.
