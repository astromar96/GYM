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

## Turning on GitHub Pages

The site is already in this branch. It needs switching on once, by hand:

1. Open **Settings → Pages** in this repository.
2. Under **Source**, choose **GitHub Actions**.

The included workflow then publishes on every push to `main`, and the page
appears at **https://astromar96.github.io/GYM/**. The first deployment takes a
minute or two.

Choosing **Deploy from a branch** (`main`, folder `/ (root)`) works just as
well — the site sits at the repository root. In that case the workflow in
`.github/workflows/pages.yml` is redundant and can be deleted.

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
