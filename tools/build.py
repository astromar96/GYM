#!/usr/bin/env python3
"""Rebuild index.html and gif/ for the Five-Day Pro Split page.

Downloads exercise photographs and step-by-step text from the open-source
free-exercise-db (public domain), turns each exercise's start/finish frame
pair into a looping two-frame GIF, and injects the programme into
tools/template.html.

Usage:  python3 tools/build.py [--out DIR]
Needs:  python3, curl or urllib, and ImageMagick (`convert`) on PATH.
"""
import argparse, json, os, re, shutil, subprocess, sys, urllib.request, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache")
SRC = "https://raw.githubusercontent.com/yuhonas/free-exercise-db/main"


def fetch(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 1024:
        return dest
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with urllib.request.urlopen(url, timeout=90) as r, open(dest, "wb") as f:
        shutil.copyfileobj(r, f)
    return dest


db_path = fetch(SRC + "/dist/exercises.json", os.path.join(CACHE, "exercises.json"))
db = {e["id"]: e for e in json.load(open(db_path))}


def ex(i, sets, reps, rest, cue, sub, tier='work'):
    e = db[i]
    steps = [s.strip() for s in e['instructions'] if s.strip()]
    steps = [s for s in steps if not re.match(r'^(Repeat for the recommended|Variations?:)', s)]
    return dict(key=i, name=e['name'], equipment=(e['equipment'] or 'body only'),
                muscles=', '.join(e['primaryMuscles']), mechanic=e['mechanic'] or 'isolation',
                sets=sets, reps=reps, rest=rest, cue=cue, sub=sub, tier=tier, steps=steps)

days = [
 dict(slug='chest', day='Monday', focus='Chest', sub='Press heavy, finish with stretch and squeeze',
  warmup='5 min easy cardio, then band pull-aparts 2 x 20 and two ramp-up bench sets (empty bar x 15, then 50% x 8).',
  ex=[
   ex('Barbell_Bench_Press_-_Medium_Grip',4,'6-8',150,'Shoulder blades pinned back and down, bar touches just below the nipple line, feet driving into the floor.','Machine bench press','main'),
   ex('Incline_Dumbbell_Press',4,'8-10',120,'Set the bench to 30 degrees, not 45 - any higher and it turns into a shoulder press.','Incline barbell press','main'),
   ex('Dips_-_Chest_Version',3,'8-12',90,'Lean the torso forward about 30 degrees and let the elbows travel wide. Staying upright makes it a triceps exercise.','Decline dumbbell press'),
   ex('Dumbbell_Flyes',3,'12',75,'Keep a soft, fixed bend in the elbows the whole way - you are hugging a barrel, not pressing.','Pec deck'),
   ex('Cable_Crossover',3,'12-15',60,'Let the hands cross past each other at the front and hold the squeeze for a full second.','Low cable crossover'),
   ex('Pushups',2,'to failure',60,'Straight line from head to heels, chest to the floor. Go until you genuinely cannot do another rep.','Weighted push-ups','finisher'),
  ]),
 dict(slug='back', day='Tuesday', focus='Back', sub='Width from vertical pulls, thickness from rows',
  warmup='5 min rower, dead hangs 2 x 20 seconds, then two light lat pulldown sets of 15.',
  ex=[
   ex('Pullups',4,'6-10',150,'Pull your elbows down to your ribs rather than thinking about getting your chin over the bar. Use a band or the assisted machine if you cannot reach 6.','Assisted pull-up machine','main'),
   ex('Bent_Over_Barbell_Row',4,'8',150,'Torso at about 45 degrees, bar to the lower ribs, back flat throughout. No heaving with the hips.','Chest-supported T-bar row','main'),
   ex('Wide-Grip_Lat_Pulldown',3,'10-12',90,'Chest up, bar to the collarbone, and do not lean back more than about 20 degrees.','V-bar pulldown'),
   ex('Seated_Cable_Rows',3,'10-12',90,'Let the shoulder blades stretch forward at the front of the rep, then pull them together at the back.','Chest-supported machine row'),
   ex('One-Arm_Dumbbell_Row',3,'10 each side',60,'Keep the hips square to the floor. Twisting the torso to finish the rep just moves the work to your lower back.','Single-arm cable row'),
   ex('Barbell_Shrug',3,'12-15',60,'Straight up, straight down, one second hold at the top. Rolling the shoulders adds nothing and irritates the joint.','Dumbbell shrug'),
   ex('Hyperextensions_Back_Extensions',2,'15',60,'Come up until your body is level with your legs and stop there. Arching past that is where people hurt themselves.','Light good mornings','finisher'),
  ]),
 dict(slug='legs', day='Thursday', focus='Legs', sub='The hardest day - do not skip it or cut it short',
  warmup='5 min bike, 20 bodyweight squats, 10 walking lunges each leg, then empty bar x 10 and 50% x 5 on the squat.',
  ex=[
   ex('Barbell_Squat',4,'6-8',180,'Brace as if you are about to take a punch, break at the hips and knees together, hit at least parallel.','Hack squat','main'),
   ex('Romanian_Deadlift',4,'8-10',150,'Push the hips back with the bar grazing your thighs. Stop when the hamstrings stretch - it is a hinge, not a squat.','Stiff-legged dumbbell deadlift','main'),
   ex('Leg_Press',3,'10-12',120,'Do not let your lower back round off the pad at the bottom, and do not slam the knees straight at the top.','Hack squat'),
   ex('Lying_Leg_Curls',3,'12',60,'Three full seconds lowering the weight. Hamstrings grow from the negative.','Seated leg curl'),
   ex('Leg_Extensions',3,'12-15',60,'One second pause at the top with the quads fully locked.','Single-leg extension'),
   ex('Standing_Calf_Raises',4,'15-20',45,'Full stretch at the bottom, two-second squeeze at the top. Short bouncy reps do nothing.','Seated calf raise','finisher'),
  ]),
 dict(slug='shoulders', day='Friday', focus='Shoulders', sub='One heavy press, then laterals and rear delts for shape',
  warmup='Band pull-aparts 2 x 20, light face pulls 2 x 15, then two ramp-up sets on the press.',
  ex=[
   ex('Standing_Military_Press',4,'6-8',150,'Squeeze the glutes and brace the abs so you press the bar up instead of leaning back under it. Bar path travels just past the nose.','Seated barbell press','main'),
   ex('Seated_Dumbbell_Press',3,'8-10',120,'Stop just short of lockout and never clang the dumbbells together at the top - keep the delts loaded.','Arnold press','main'),
   ex('Side_Lateral_Raise',4,'12-15',60,'Lead with the elbows, stop at shoulder height, lower slowly. Light and strict - this is the one that builds width.','Cable side lateral'),
   ex('Reverse_Flyes',3,'12-15',60,'Thumbs pointing down, slight elbow bend, pull wide rather than straight back.','Reverse pec deck'),
   ex('Face_Pull',3,'15',60,'Rope to the forehead, hands finishing high and wide. The best shoulder insurance there is.','Band pull-apart'),
   ex('Front_Dumbbell_Raise',2,'12-15',45,'Only worth doing if your front delts are not already cooked from pressing. Two sets is plenty.','Plate front raise','finisher'),
  ]),
 dict(slug='arms', day='Saturday', focus='Arms and core', sub='Alternate biceps and triceps, keep the rests short',
  warmup='Two light sets of 15 on curls and pushdowns to get blood into the elbows.',
  ex=[
   ex('Barbell_Curl',4,'8-10',90,'Elbows pinned to your sides. If your shoulders swing forward to start the rep, the bar is too heavy.','EZ-bar curl','main'),
   ex('Close-Grip_Barbell_Bench_Press',4,'8-10',120,'Hands at shoulder width - any narrower punishes the wrists. Keep the elbows tucked in close.','Triceps dips','main'),
   ex('Incline_Dumbbell_Curl',3,'10-12',60,'Bench at 45 degrees with the arms hanging straight down behind you. Biggest stretch the biceps gets.','Preacher curl'),
   ex('Lying_Triceps_Press',3,'10-12',60,'Lower to the forehead or just behind it and keep the upper arms angled slightly back so tension never drops off.','Overhead rope extension'),
   ex('Alternate_Hammer_Curl',3,'12',45,'The neutral grip builds the brachialis, the muscle underneath that pushes the biceps peak up.','Rope hammer curl'),
   ex('Triceps_Pushdown',3,'12-15',45,'Elbows glued to your ribs, full lockout at the bottom, control the weight on the way back up.','Rope pushdown'),
   ex('Hanging_Leg_Raise',3,'12-15',45,'Curl the pelvis up at the top instead of just swinging the legs forward.','Captain chair knee raise'),
   ex('Plank',3,'45-60 sec',45,'Squeeze the glutes and abs hard. A shaking 45 seconds beats a comfortable three minutes.','Ab wheel rollout','finisher'),
  ]),
]


# What each demonstration photograph is actually loaded with, read off the
# frames themselves rather than the database's coarse `equipment` field.
LOADING = {
    "Barbell_Bench_Press_-_Medium_Grip": "Barbell + plates",
    "Incline_Dumbbell_Press": "Dumbbells",
    "Dips_-_Chest_Version": "Bodyweight",
    "Dumbbell_Flyes": "Dumbbells",
    "Cable_Crossover": "Cable stack",
    "Pushups": "Bodyweight",
    "Pullups": "Bodyweight",
    "Bent_Over_Barbell_Row": "Barbell + plates",
    "Wide-Grip_Lat_Pulldown": "Cable stack",
    "Seated_Cable_Rows": "Cable stack",
    "One-Arm_Dumbbell_Row": "Dumbbells",
    "Barbell_Shrug": "Barbell + plates",
    "Hyperextensions_Back_Extensions": "Bodyweight",
    "Barbell_Squat": "Barbell + plates",
    "Romanian_Deadlift": "Barbell + plates",
    "Leg_Press": "Plate-loaded",
    "Lying_Leg_Curls": "Weight stack",
    "Leg_Extensions": "Weight stack",
    "Standing_Calf_Raises": "Plate-loaded",
    "Standing_Military_Press": "Barbell + plates",
    "Seated_Dumbbell_Press": "Dumbbells",
    "Side_Lateral_Raise": "Dumbbells",
    "Reverse_Flyes": "Dumbbells",
    "Face_Pull": "Cable stack",
    "Front_Dumbbell_Raise": "Dumbbells",
    "Barbell_Curl": "Barbell + plates",
    "Close-Grip_Barbell_Bench_Press": "Barbell + plates",
    "Incline_Dumbbell_Curl": "Dumbbells",
    "Lying_Triceps_Press": "EZ bar + plates",
    "Alternate_Hammer_Curl": "Dumbbells",
    "Triceps_Pushdown": "Cable stack",
    "Hanging_Leg_Raise": "Bodyweight",
    "Plank": "Bodyweight",
}

for i, d in enumerate(days, 1):
    d['n'] = i
    secs = sum(e['sets'] * (e['rest'] + 45) for e in d['ex'])
    d['mins'] = int(round((secs / 60 + 8) / 5.0) * 5)
    d['totalSets'] = sum(e['sets'] for e in d['ex'])
    for j, e in enumerate(d['ex'], 1):
        e['id'] = f"d{i}e{j}"
        e['load'] = LOADING[e['key']]


def build_gifs(outdir):
    if not shutil.which("convert"):
        sys.exit("ImageMagick `convert` not found on PATH - install imagemagick.")
    os.makedirs(outdir, exist_ok=True)
    for d in days:
        for e in d["ex"]:
            key = e["key"]
            frames = []
            for n in (0, 1):
                url = "%s/exercises/%s/%d.jpg" % (SRC, urllib.parse.quote(key), n)
                frames.append(fetch(url, os.path.join(CACHE, "frames", "%s__%d.jpg" % (key, n))))
            gif = os.path.join(outdir, key + ".gif")
            subprocess.run(["convert", "-delay", "55", frames[0], frames[1],
                            "-resize", "460x", "-coalesce", "-colors", "72",
                            "-dither", "FloydSteinberg", "-layers", "Optimize",
                            "-loop", "0", gif], check=True)
    return sum(len(d["ex"]) for d in days)


def build_page(out_html):
    tpl = open(os.path.join(ROOT, "tools", "template.html")).read()
    marker = "/*__PROGRAM__*/"
    if marker not in tpl:
        sys.exit("template.html is missing the %s marker" % marker)
    data = json.dumps(days, separators=(",", ":"))
    open(out_html, "w").write(tpl.replace(marker, data))
    return len(data)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=ROOT, help="output directory (default: repo root)")
    a = ap.parse_args()
    out = os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)
    n = build_gifs(os.path.join(out, "gif"))
    size = build_page(os.path.join(out, "index.html"))
    open(os.path.join(out, ".nojekyll"), "w").close()
    print("%d exercises across %d days" % (n, len(days)))
    print("wrote %s (%d bytes of programme data)" % (os.path.join(out, "index.html"), size))
    print("wrote %d gifs to %s" % (n, os.path.join(out, "gif")))
