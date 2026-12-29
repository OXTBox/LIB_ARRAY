# LIB_ARRAY

Start here: the map of OXTBox, a family of game engines, vector games and tools written in xTalk, the HyperCard family of languages (0.9, early access).

<!-- PICTURE SLOT: four pictures: a vector game, a raylib example, the Menu Screen Maker, the Energy Editor -->

**You need:** Windows and [Git](https://git-scm.com) to play. Developers also want an xTalk IDE such as OXT-Beyond. Everything together is a download of roughly 200 MB, and the folders must stay side by side with their names unchanged.

**Start it:**

**Players: start here**
1. Download [get_everything.bat](https://github.com/OXTBox/LIB_BAT/blob/main/get_everything.bat) (the download button at the top right of that page), put it in an empty folder and double-click it. It makes a folder `projects` with all the parts.
2. In `projects/LIB_SCREENS/games`, double-click `GameList.exe`. Windows warns that the program is not signed: choose **More info**, then **Run anyway**.
3. Pick a game in the list, such as Canyon: arrow keys and Return, or a click. Close the game and the list is back.

**Developers: start here**
1. Take only the part you want; each first page says what it needs:

   | You want | Go to |
   |---|---|
   | the Game Player kit: one small program that plays any of our games | [LIB_DEV](https://github.com/OXTBox/LIB_DEV) |
   | the Vibecode3D Library, all games in one window | [the download](https://xaction.itch.io/vibecode3dgames), its script in [LIB_PUBLIC](https://github.com/OXTBox/LIB_PUBLIC) |
   | how its Windows installer and zip are made | [LIB_INSTALLER](https://github.com/OXTBox/LIB_INSTALLER) |
   | to read or write a vector game | [LIB_GAMES](https://github.com/OXTBox/LIB_GAMES) |
   | raylib from xTalk scripts | [raylib-xtalk](https://github.com/OXTBox/raylib-xtalk) |
   | energy weapons | [LIB_EMITTERS](https://github.com/OXTBox/LIB_EMITTERS) (Energy Editor) |
   | xTalk in Python | [xtalk_py](https://github.com/OXTBox/xtalk_py) |
   | game menus | [LIB_SCREENS](https://github.com/OXTBox/LIB_SCREENS) (Menu Screen Maker) |
   | games built from parts | [LIB_COMFY](https://github.com/OXTBox/LIB_COMFY) (Comfy Games) |
   | stacks as JSON | [LIB_XTJSON](https://github.com/OXTBox/LIB_XTJSON) |

2. Or get all of it with `get_everything.bat`, as above.
3. Read `WHAT_IS_ALL_THIS.txt` (how it fits together) and `HOW_TO_USE_APPS.txt` (every program and what it needs).

**Ask or report:** [Issues](https://github.com/OXTBox/LIB_ARRAY/issues) for bugs, [Discussions](https://github.com/orgs/OXTBox/discussions) for questions.

---

## More about this project

`~/projects` as a whole is the **LIB_ARRAY**: the game engines, the games and the LIB_* libraries
they share (LIB_SYSTEM/LIB_ALPHA.md, line 12). This repository holds only the owner's notes about
the whole array; the rules and the map of every LIB are in `LIB_SYSTEM/LIB_ALPHA.md`, the work in
`LIB_SYSTEM/STATUS.md` and `TODO.md`.

| File | What |
|---|---|
| `Notes To Claude 756PM_11_12_2026.txt` | the owner's notes that started LIB_ALPHA (window titles, LIB_OMEGA) |
| `✳LIB_ARRAY.txt` | a saved session transcript: the request for the whole-project TODO list |
| `✳ Spark assigned work status.txt` | a saved status report of Spark's assigned work |

## Start here

- `WHAT_IS_ALL_THIS.txt`: the whole array in 3D-engine terms (the two engines, game cards,
  cellmaps, ComfyUI generation, the LIB_* family).
- `WEB_PLAN.md`: where we go next: the games in a web page, without LiveCode (`web_spike/` is the proof).
- `HOW_TO_USE_APPS.txt`: every program, stack and helper board, which file is current, and what
  it needs around it.

The same three files sit in the root of the `projects` folder (copies; the root is not a repository).

## Get everything

All 46 projects live in the GitHub organisation **OXTBox**. Two ways to get them all at once:

- **One zip** (a snapshot, nothing to install): the newest `LIB_ARRAY_<date>.zip` on this project's
  Releases page. Unzip it and every project is a folder side by side.
- **One command** (projects you can update and send changes back from): `./get_everything.sh`
  (Linux, Mac, WSL) or `LIB_BAT/get_everything.bat` (Windows, double-click). Run it again to update.
  It gets only the projects your GitHub account can see.

## Licence

MIT (see `LICENSE`), Copyright (c) 2026 xAction.
