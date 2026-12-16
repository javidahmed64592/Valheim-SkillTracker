# Changelog

## Unreleased

- The mod's safety net for game updates takes less time each frame. Nothing changes in play.

## 1.1.0

- **Settings apply live:** saving the config file applies the changes straight away, without a restart. The log lists the settings that changed.

## 1.0.1

- The mod's safety net for game updates no longer wraps the game's item and prefab startup methods, which Jotunn tracks; doing so could drop the game to a few frames a second. Nothing changes in play.

## 1.0.0

- First stable release.
- **Safer after game updates:** if an update breaks the mod, it turns itself off cleanly and says so in one log line, instead of throwing errors.
- Updated Jotunn to 2.30.3.

## 0.1.1

- No longer logs warnings about a missing LiberationSans SDF font.

## 0.1.0

First release.

- Skills you earn experience in show below the minimap with their icon, level and progress towards the next level.
- The experience of each gain rises beside them.
- Up to three skills at once, each fading out a few seconds after its last gain; the level flashes gold on a level-up.
