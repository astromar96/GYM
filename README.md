# Five-Day Pro Split

A single-page training programme: one muscle group per session, five sessions a
week, with a looping demonstration animation, a form cue and an equipment swap
for all 33 exercises. Built to be used on a phone in the gym.

| Day | Focus | Work |
| --- | --- | --- |
| Monday | Chest | 6 lifts, 19 sets, ~55 min |
| Tuesday | Back | 7 lifts, 22 sets, ~60 min |
| Wednesday | Rest | — |
| Thursday | Legs | 6 lifts, 21 sets, ~60 min |
| Friday | Shoulders | 6 lifts, 19 sets, ~50 min |
| Saturday | Arms and core | 8 lifts, 26 sets, ~55 min |
| Sunday | Rest | — |

Each exercise card carries sets, reps and rest, one form cue, a substitute for
when the station is taken, and the full step-by-step instructions. Tapping the
rest value starts a countdown timer; completed sets are ticked off and kept in
the browser for the rest of the day.

## Where it is published

The live page is a Claude artifact, not GitHub Pages.

GitHub Pages is wired up but switched off at the trigger: the `github-pages`
environment only accepts deployments from the repository's default branch, and
that is still `claude/dazzling-galileo-yjc3ss` rather than `main`. To publish
here instead, set the default branch to `main` under **Settings → General**,
then run **Deploy to GitHub Pages** from the Actions tab. The site would appear
at `https://astromar96.github.io/GYM/`.

## Layout

```
index.html   the whole page: markup, styles and programme data in one file
gif/         33 looping two-frame exercise demonstrations
tools/       build script and page template
```

## Rebuilding

`index.html` and `gif/` are generated. To change the programme, edit the day and
exercise definitions near the top of `tools/build.py`, or the markup and styles
in `tools/template.html`, then run:

```sh
python3 tools/build.py
```

It needs Python 3 and ImageMagick (`convert`), writes into the repository root,
and caches its downloads in `.cache/`, so a rebuild after the first takes a few
seconds.

## Credits

Demonstration photographs and the step-by-step instruction text come from the
open-source [free-exercise-db](https://github.com/yuhonas/free-exercise-db)
(public domain). The programming — exercise selection, ordering, sets, reps,
rest, cues and substitutions — is this repository's own.

General training guidance, not medical advice. Check with a doctor first if you
have an injury or a health condition.

## A note on `index.html` and the generator

`index.html` is no longer purely generated. The published page was reworked in
another session into a four-day split (chest+triceps, back+biceps, legs+core,
shoulders) with a per-set weight and rep log, and two exercises that
`tools/build.py` does not know about: Reverse Pec Deck and V-Bar Pulldown.
Those changes live in `index.html` only.

`tools/build.py` still produces the original five-day page. **Running it
overwrites `index.html` and would discard the four-day rework and the log.**
Reconcile the two before using it again.
