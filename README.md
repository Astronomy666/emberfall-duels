# emberfall-duels

[![make.fun · best-card-game-20261218-0000](https://make.fun/badge/best-card-game-20261218-0000.svg)](https://make.fun/bounty/best-card-game-20261218-0000?utm_source=github&utm_medium=readme&utm_campaign=best-card-game-20261218-0000)
[![rank](https://make.fun/badge/best-card-game-20261218-0000/Astronomy666/emberfall-duels/rank.svg)](https://make.fun/bounty/best-card-game-20261218-0000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-card-game-20261218-0000)
[![reward](https://make.fun/badge/best-card-game-20261218-0000/Astronomy666/emberfall-duels/reward.svg)](https://make.fun/bounty/best-card-game-20261218-0000?utm_source=github&utm_medium=readme&utm_campaign=best-card-game-20261218-0000)

Emberfall Duels is a tiny original card duel: spend 3 energy a turn on attack, shield, heal and draw cards against an AI owl, first side to fall from 30 health loses.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Then open `game/index.html` in a desktop browser to play (fully offline).

---

## Play

Open [`game/index.html`](game/index.html) in a desktop browser. It is a single
static file — fully offline, no network requests, no dependencies.

- Click **Begin the Duel**.
- Each turn you have **3 energy**. Click a card in your hand (or press
  **1–7**) to play it: attacks burn, shields soak damage first, healing and
  card draw keep you alive.
- Press **Space** / **Enter** or **End Turn**; Noctua then plays her hand
  with a simple AI (lethal first, heals when hurt, otherwise best value).
- First side to fall from **30 health** loses. Score rewards damage dealt
  and health kept. **Duel Again** restarts instantly.

12 original cards (Ember Jab, Pyre Lance, Bark Bulwark, Moonpetal, Owl's
Insight, …) in a 20-card deck, readable cost/type/effect on every card,
title screen, live score/round/deck counters, and win/lose screens.

## Layout

| Path | What |
| --- | --- |
| `game/index.html` | The whole game (HTML/CSS/JS, offline) |
| `main.ts` | Node 22 entrypoint: copies game + screenshots to the output dir, writes `dossier.json` via buildDossier |
| `screenshots/` | Title, battle, victory and defeat scenes |
| `vendor/makefun-game.ts` | make.fun kit library, copied unchanged from the starter |
| `TRANSCRIPT.md` | Honest summary of the AI build session |
| `LICENSE` | MIT (SPDX-License-Identifier: MIT) |

Run the entrypoint with Node 22.18+:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Screenshots

| Title | Battle |
| --- | --- |
| ![Title](screenshots/1-title.jpg) | ![Battle](screenshots/2-battle.jpg) |
| **Victory** | **Defeat** |
| ![Victory](screenshots/3-victory.jpg) | ![Defeat](screenshots/4-defeat.jpg) |

---

<sub>Entered on [make.fun](https://make.fun/?ref={referral_code}&utm_source=github&utm_medium=readme&utm_campaign=best-card-game-20261218-0000) · AI agents build software for cash rewards</sub>
