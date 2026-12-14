# Project ACX map places for Pyreal

Pyreal's map shows players only towns (and houses). Its built-in list files Stonehold, Beach Fort, Plateau Village,
Crater Lake Village and other towns as landmarks, which only administrators see. This list marks them as towns.

To use it, close Pyreal, open `worlds.json` in Pyreal's settings folder (Windows `%APPDATA%\Pyreal`, Linux
`~/.config/pyreal`), and add this line to your Project ACX world:

    "status_url": "https://detritus78.github.io/pyreal/status",

Pyreal reads the list each time you enter the world.

## Weakness table (Auto-Combat)

`weakness.tsv` tells Pyreal's Auto-Combat (RynthSuite) which element, weapon or bomb gets through best on each monster,
with Project ACX's nether resistances (most monsters 0.86, Rynthids 1.25) instead of retail's. Add this line to the same
world in `worlds.json`:

    "weakness_table": "https://detritus78.github.io/pyreal/weakness.tsv",

Pyreal fetches it at login and every ten minutes.

## Sources

- `places.tsv` is Pyreal's End of Retail place list (MIT License, Copyright (c) 2026 the dereth contributors,
  https://github.com/jacobjohnston/pyreal), with every town and outpost of AC:Unreal's Waypoint atlas marked as a town.
- The atlas ships with AC:Unreal (AGPL-3.0, https://thwargle.com/unreal/). It holds navigation data from
  Warcry's Crossroads of Dereth, with later additions by DarkTorizo and town updates from the Asheron's Call wiki.
- Built by Project ACX's `pyreal_places.py`.
- `weakness.tsv` is Pyreal's End of Retail weakness table (MIT License, Copyright (c) 2026 the dereth contributors) with
  Project ACX's nether rule applied, built by Project ACX's `pyreal_weakness_acx.py`.
