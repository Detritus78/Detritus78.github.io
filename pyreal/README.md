# Project ACX map places for Pyreal

Pyreal's map shows players only towns (and houses). Its built-in list files Stonehold, Beach Fort, Plateau Village,
Crater Lake Village and other towns as landmarks, which only administrators see. This list marks them as towns.

To use it, close Pyreal, open `worlds.json` in Pyreal's settings folder (Windows `%APPDATA%\Pyreal`, Linux
`~/.config/pyreal`), and add this line to your Project ACX world:

    "status_url": "https://detritus78.github.io/pyreal/status.json",

Pyreal reads the list each time you enter the world.

## Sources

- `places.tsv` is Pyreal's End of Retail place list (MIT License, Copyright (c) 2026 the dereth contributors,
  https://github.com/jacobjohnston/pyreal), with every town and outpost of AC:Unreal's Waypoint atlas marked as a town.
- The atlas ships with AC:Unreal (AGPL-3.0, https://thwargle.com/unreal/). It holds navigation data from
  Warcry's Crossroads of Dereth, with later additions by DarkTorizo and town updates from the Asheron's Call wiki.
- Built by Project ACX's `pyreal_places.py`.
