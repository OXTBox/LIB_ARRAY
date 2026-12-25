# The web plan: Vibecode3D without LiveCode

25 December 2026. Draft 1, by Claude, for the owner to correct. Everything under "Measured" was run, not guessed.

## In short

1. **The LiveCode program is already gone from the way.** `xtalk_py` runs the engine and the games without it.
2. **The games already play in a web page,** with their scripts unchanged (`web_spike/`). The light ones run at full speed, the heavy ones
   are too slow, because Python in a browser is slow.
3. **So: one language, TypeScript.** The engine contract becomes a TypeScript engine; the old games come along through a translator;
   new games are built from parts, by AI and by a node board. Rust and Rattle are not needed.
4. **xTalk stays as the heritage language**: it can be read, played and translated. Nobody has to write it.

## Measured (25 December, on a Linux machine with no LiveCode)

| Question | Answer |
|---|---|
| Does the Python runtime agree with LiveCode 9.6.3? | 469 of 469 recorded answers; 943 of 943 when translated |
| How many drawing calls do the games need? | 22 different ones, all 68 game scripts together (80 pictures each, no keys pressed) |
| Do all games start on the browser drawing layer? | 68 of 68, no script errors in 200 steps (run outside the browser, no keys pressed) |
| In Chromium: Canyon, Hunter, Rock Field | 60 pictures a second |
| In Chromium: Nine Ball, uDead, Vector Toss | about 5 to 10, 7 and 4 pictures a second: not playable |
| Where does the time go? | nearly all in Python. Drawing takes 0.3 to 2 thousandths of a second a picture |
| Time to start in the page | 5 to 10 seconds |
| How many games stay inside the engine contract? | 45 of 68, not counting `Loading.Go`, a call to the optional loading screen that 44 scripts share. (The checker itself says 14: it counts that call as a debt) |

The six games named were opened in a real browser; keys were tried in Nine Ball and Rock Field only. The machine has no graphics card, so
an ordinary PC may do better. The drawing-call count can grow when games are played deeper.

## The languages asked about

| Language | What it is | For us |
|---|---|---|
| **TypeScript** | JavaScript with its mistakes caught before it runs. The browser's own language | **Yes.** Engine, games and interface in one. AI writes it well |
| JavaScript | what TypeScript turns into | only as the result |
| Rust | fast and strict; can run in a browser beside JavaScript | **Not now.** It makes heavy sums fast; our sums are light once Python is out. Can be added later for one slow part |
| Rattle ("Rabble") | Anthropic's language for programs with mathematical proofs of correctness (Dec 2026) | **No.** Makes x86 Linux programs only, nothing for browsers; its own page says "Research preview. Not maintained" |
| Python | what we have | **Stays** as the workshop: referee, translator, Comfy Games maker |

## Off the shelf: what to take

| Need | Take | Licence | Why |
|---|---|---|---|
| Node board | **React Flow** (xyflow) | MIT | active, saves as plain data, can look like anything |
| Node board, other choice | litegraph.js | MIT | ComfyUI's board grew from it; closer to the ComfyUI look |
| Solid 3D (xRay look) | **Three.js** | MIT | the most used 3D library of the web; only when we leave pure lines |
| Whole editors | PlayCanvas editor (MIT), Babylon.js editor (Apache-2.0) | | look and learn; adopting one means our games live in its world |
| ComfyUI itself | keep our node pack working | GPL-3.0 | see below |

**ComfyUI:** the right idea, the wrong container. LIB_COMFY proved the idea: parts as nodes, a seed, a fair game out. But ComfyUI is made for
running image models, and a player would have to install it. LIB_COMFY's plan says it must be "absolutely effortless for the end user", so our own page
gets a node board with the same parts. ComfyUI stays a way in for people who already have it, and the place to make pictures.

## The shape

```
   node board      talk to the AI      old xTalk games
        \                |                  |  translator (made from xtalk_py's)
         \               |                  |
          +------ a game (TypeScript, or parts + numbers as JSON) ------+
                                 |
                      THE ENGINE CONTRACT  (76 calls, 11 messages, 13 shared values)
                                 |
                     engine in TypeScript: scene, meshes, collisions, words, sound
                                 |
                  vector lines (first)   |   Three.js solids (later)
                                 |
                       a web page: open a link and play
```

The contract is what survives. It is our 90-odd words, it is written down, and it has a checker. It stops being a promise about xTalk and becomes
the engine's front door in any language.

## The road

Each step ends with something to play.

| Step | What | Done when |
|---|---|---|
| **W0** | The spike | done: `web_spike/` |
| **W1** | Translator: xTalk to JavaScript | done, in `OXTBox/LIB_WEB`: the recorded LiveCode answers come out right; all 68 games draw what xtalk_py draws; Vector Toss plays at over 50 pictures a second in the page |
| **W2** | A public arcade page: choose a game, play it. Pause menu, sound, mouse look, "..." menu, phone buttons, start screen, glow: done. Next: put it on a web address, try it on real phones | a stranger plays with one click, no install |
| **W3** | The engine by hand in TypeScript, contract call by call, compared with the old engine picture by picture | the games inside the contract play the same on both |
| **W4** | The maker: LIB_COMFY's genres on a web node board, "Make a new one", and an AI box that writes game parts | a new game is made and shared without leaving the page |
| **W5** | The editors people miss most: BitEditor and cellmaps, Menu Screen Maker, Energy Editor | the owner prefers them to the old ones |

W1 before W3 on purpose: the translator saves all 68 games at once and gives the new engine something to be measured against.

## What stays, what stops

- **Stays:** the games, the contract, the cellmaps, BVH clips, word lists, the look, every recorded LiveCode answer (they are the referee now).
- **Goes quiet:** the LiveCode Builder bridge and DLLs, new `.livecode` / `.oxtstack` windows, the installers, new controls for the Python window.
- **Do soon, while LiveCode still runs:** harvest every stack worth keeping to JSON, and record any answers still missing. It is the one
  job here that gets harder with time.

## Risks

- The translator will meet xTalk's odd corners (text that is a number, chunks, `do`). The recorded answers catch these.
- 23 scripts reach outside the contract somewhere, and `Loading.Go` has to become part of it. W1 carries them as they are; W3 has to mend them or add the calls.
- Licence: scripts made from the GPL engine stay GPL-3.0, on a web page too. An engine written fresh from the contract can be MIT, if it is really
  written fresh and not translated. Worth deciding before W3.

## For the owner to decide

1. New repository for this (`LIB_WEB`)? Decided: yes, it is there.
2. Step W1 first (all old games fast), or W4 first (the maker, on new games only)? Decided: W1, done.
3. Which five games must be perfect first?
