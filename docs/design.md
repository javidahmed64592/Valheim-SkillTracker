# Skill Tracker: Design

## Aim

Show what trains a skill, as it happens: the skill, its level, the progress to the next one, and the experience of every gain. The idea is RuneScape's experience drops. It started as a way to test ActiveCombat's changes to skills, and became a mod of its own for all skills.

## How It Works

- **`Skills.RaiseSkill` is the one place every gain goes through**, including Dodge, which skips `Player.RaiseSkill`. `SkillGain` works out the experience the same way as the game: the skill's step × the factor × the world's skill rate.
- **`TrackerPanel`** draws up to three rows below the minimap, which fade out a few seconds after their last gain. Experience rises beside its row, and the level flashes gold when it goes up.
- **The progress comes from the game's own `GetLevelPercentage`.** So it follows a mod that changes how much experience a level needs, such as ActiveCombat, without knowing about it.

## Decisions

- **It only shows things.** Nobody else needs the mod, and all settings are the player's own.
- **No text of its own.** Skill names are the game's tokens, so there is no `Translations` folder.
- **Everything is core.** The mod does one thing, so there is no part to turn off on its own.
