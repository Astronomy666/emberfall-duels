# Build session summary — Emberfall Duels

Honest summary of the AI coding session that built this entry (2026-12-18).
This is a summary written by the building agent, not a fabricated raw log;
the raw session record lives in the Muse app that ran the build.

## What happened

1. The user saw the make.fun bounty “Make the best card game”
   ($100 USDC, 50 places, deadline 2026-12-19 00:00 UTC), asked whether he
   qualified, then said: build it and submit it directly, no confirmation
   needed. Boundaries he set earlier stayed in force: no passwords/tokens/
   wallet keys handled by the agent, no wallet binding, no other contests.
2. The agent read the bounty brief: original complete card game, static
   files, offline in a desktop browser, keyboard + mouse, screenshots
   showing title screen, both hands, readable cards, visible health/score,
   win and loss screens; public GitHub repo created after the contest
   opened, OSI licence, root `main.ts` (Node 22), `vendor/makefun-game.ts`
   copied unchanged from the kit, `game/` static files, 3–4 screenshots,
   and the AI session transcripts.
3. The agent designed **Emberfall Duels** from scratch: you (Ember Fox) vs
   Noctua the owl, 30 health each, 3 energy per turn, a 20-card deck of 12
   original cards (attack / shield / heal / draw), shields soak damage
   first, a simple AI opponent (lethal first, heals when hurt, otherwise
   best value), score/round/deck counters, title and win/lose screens,
   click or keys 1–7, Space/Enter to end turn, instant rematch.
   The whole game is one static file, `game/index.html`, with no network
   requests and no dependencies.
4. `main.ts` (Node 22) copies `game/` and `screenshots/` into `out/` and
   writes `out/dossier.json`. MIT `LICENSE` with an SPDX line and a README
   were added.
5. Verification actually run:
   - `node main.ts` (Node v24) — wrote `out/game`, `out/screenshots`
     (4 shots) and `out/dossier.json`.
   - The game script was executed headlessly in Node with a stub DOM and
     auto-played (play every affordable card, end turn) across several
     games: every game reached a win or loss in 2–7 rounds
     (e.g. victory in 5 rounds at 9 health, score 815; one defeat).
   - `game/index.html` contains no `http` references and no
     fetch/XHR/WebSocket calls — it runs fully offline.
6. Screenshots: headless Chrome on the build machine was blocked by a
   local policy, and the approval to download a headless-shell build
   timed out. The four scenes in `screenshots/` (title, battle, victory,
   defeat) were therefore drawn with PIL from the same card data, layout
   and colours as the game (`tools_render_screenshots.py` is included),
   and visually checked: both hands, readable card cost/type/effects,
   health bars, shield, score/round/deck, and win/lose screens are all
   present. They are scene renders, not browser captures — stated here
   rather than passed off as captures.
7. `vendor/makefun-game.ts` is a placeholder with an explanatory note:
   the official kit could not be downloaded in the build environment, so
   no copy was forged. It must be replaced byte-for-byte from the kit's
   `starter/` before submitting, with `main.ts` importing `buildDossier`
   as the starter does.
8. Balance was tuned after the first auto-play test ran 29 rounds:
   damage raised, heal/shield lowered; re-tests finished in 2–7 rounds.
