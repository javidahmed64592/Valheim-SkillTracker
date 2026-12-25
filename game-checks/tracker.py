"""The skills that show below the minimap as they grow.

    devharness --profile Dev check game-checks/tracker.py --use bin/Release/SkillTracker.dll
"""

import math
import re
import time

from valheim_devharness.game import plain

MODS = ["SkillTracker"]

# Flat, open ground in the test world.
SITE = (-283, 283)


def before_each(game):
    """Start at noon on open ground, unnoticed, with no skill on the screen."""
    game.console("tod 0.5")
    game.console("env Clear")
    game.cheat("god", True)
    game.cheat("ghost", True)
    if not game.state()["takesInput"]:
        game.press("Escape")
    game.wait_until(lambda: game.state()["takesInput"], "the windows to close")
    if math.dist(game.state()["position"][::2], SITE) > 50:
        game.console(f"goto {SITE[0]} {SITE[1]}")
        game.wait_until(lambda: arrived(game), "the character to arrive", timeout=60)
        # The ground takes a moment to load around it.
        time.sleep(5)
    game.move([SITE[0], 600, SITE[1]])
    game.wait_until(lambda: not {"Run", "Jump"} & set(texts(game)), "the skills to fade", timeout=30)


def arrived(game):
    """Whether the character is standing still at the site, after the teleport."""
    before = game.state()["position"]
    time.sleep(0.5)
    after = game.state()["position"]
    return math.dist(after[::2], SITE) < 5 and math.dist(before, after) < 0.01 and after[1] > 31


def texts(game):
    """The texts at the right of the screen, below the minimap."""
    windows = game.windows()
    width = windows["size"][0]
    return [plain(text["text"]) for text in windows["texts"] if text["at"][0] > width * 0.7]


def check_running_shows_the_run_skill(game):
    """Running shows the Run skill and the experience of each gain, and it fades a while after."""
    with game.controls.held("Shift+W"):
        game.wait_until(lambda: "Run" in texts(game), "the Run skill to show")
        game.wait_until(
            lambda: any(re.fullmatch(r"\+[0-9.]+", text) for text in texts(game)),
            "the experience of a gain to show",
        )
    game.expect("Jump" not in texts(game), "only skills that grow to show")
    game.wait_until(lambda: "Run" not in texts(game), "the Run skill to fade", timeout=30)


def check_two_skills_at_once(game):
    """Jumping while running shows both skills."""
    with game.controls.held("Shift+W"):
        time.sleep(1.5)
        game.press("Space")
        game.wait_until(lambda: {"Run", "Jump"} <= set(texts(game)), "both skills to show")
