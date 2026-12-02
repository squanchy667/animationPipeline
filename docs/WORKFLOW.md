# Workflow: one fighter from photos to playable

Learned on two fighters of a 2D fighting game: a dagger fighter (24 clips, a lot of retakes) and an axe fighter
(13 clips in one pass, then 3 extra for the walk).
Read this before starting a new fighter. Clip grouping is in [CLIP-PLAN.md](CLIP-PLAN.md); prompt wording rules are in
[SCRIPT-PROMPTS.md](SCRIPT-PROMPTS.md).

## The order that works

| Step | What happens | Who decides |
|---|---|---|
| 1. Kit | A table of every move with its buttons, next to an existing fighter's | The owner approves |
| 2. Design | 3 options from photos, one picked, small edits | The owner approves |
| 3. Stance | One wide fighting-stance image, the start of every video | Check the size, no approval needed |
| 4. Test clip | Clip 1 only. Check the face, outfit and weapon hold for 15 s | Stop here if they do not |
| 5. All clips | The other 12, one after another | |
| 6. Picks and pack | Frames chosen, packed, smoothness check, tests | |
| 7. Viewer | A page with every move as a button | The owner reviews here first |
| 8. Game | Play it yourself, then hand it over | The owner plays |

**Nothing is generated before steps 1 and 2 are approved.** The axe fighter's first video was made from an invented kit and
an old design and was thrown away.

## 1. Kit

- Use the same slots for every fighter: three lights, crouch light, heavy, crouch heavy, up heavy, two air attacks, three specials,
  grab, ultimate. The shared set (idle, walk, block, hits, fall, intro, win) comes on top.
- Show it as one table: buttons, the existing fighter's move, the new fighter's move. That table is what gets approved.
- Anything that needs the game engine (a returning projectile, a vanish) is written down for whoever owns the engine the same day.

## 2. Design

- Upload the person's photos plus the approved design of an existing fighter. Say in the prompt that the last image is
  "only a style reference: copy its drawing style, line weight, colouring and body proportions, but nothing of that
  character". Without it the style drifts.
- Describe the real face and the real clothes first, then the costume layer on top.
- Make three options that differ in how much costume is added (light, medium, full). The light one was picked both times.
- Changes after the pick are edits of that image, one change per edit ("only one change: the axe is bigger").

## 3. Stance image

- 16:9, fighting stance, strict side view facing right, body about 57% of the frame height, feet at 80% down.
- Grok cannot hit a size. Asking to "zoom out" gave 77%, then 42%. Fix the size locally: shrink the picture onto a
  wider green canvas, and upload that file as the start image of every clip.
- Keep the tall master image as `reference.png` for the portrait and face icon.

## 4 and 5. Clips

- 13 clips of 15 s at 720p, grouped as in CLIP-PLAN.md. Two attacks per clip, or up to four short poses.
- Every prompt: per-second script, a frozen pause after each move, back to the fighting stance, then the LOCK block.
- Clip 1 is the test. If the face or weapon changes during it, fix the design or the LOCK before spending more.
- The loop for each clip: open grok.com/imagine, upload the stance image, switch to Video, check it reads 720p and 15s,
  type the prompt, submit, wait about 50 s, download, file the video and cut its frames, then start the next one.
- Type prompts into the page. Do not paste from the clipboard: the person at the computer may have copied something
  else in the meantime.
- Find buttons by name each time; their positions and ids shift between page loads.

### What Grok gets wrong, and what to write instead

| Problem | What works |
|---|---|
| Any jump leaves the frame | Film air poses as "a very tight squat balanced on his toes, knees tucked to his chest, feet never leave the ground" |
| Turns to the camera | "seen from the side, his nose pointing at the right edge of the frame"; never "arms spread wide" |
| A second hand or person appears in grabs | "He is completely alone: no second person and no other hand ever appears" |
| Walk becomes a jog, or he stands still | Give the walk a whole clip: "walking in place, like on a treadmill, continuously, at least eight steps, never stands still" |
| In-stance shuffle steps (fencer footwork) | Not possible so far: it draws an ordinary walk |
| Weapon head vanishes at full extension | Skip those frames when picking; expect fewer drawings in wide swings |
| He does not return to his stance at the end | Say "exactly as at the start"; if it still fails, borrow the last drawing from the idle |
| Thrown weapon drawn flying, blurred | Do not use it. Cut the weapon from a frame where it is held still, and let the engine fly it |
| Beard, hair or outfit drifts | Name every item in the LOCK, and add "that never grows or changes" to the one that drifted |

## 6. Picks and pack

- One drawing per engine step: the number of frames picked for a move equals the length of its `durations`.
- Put every drawing on the ground line automatically (lowest body pixel to the anchor) before looking at anything else.
- Loops (idle, walk): find the cycle by comparing silhouettes, do not guess it from the sheet. A good loop scores above
  0.95; the walk clips that looked "weird" scored 0.75.
- Check which way a walk travels by eye before using it, whatever the prompt asked for.
- Run a smoothness check on the packed strips (feet on the ground line, body position between drawings, loop seams).
  Ours must show no fail on feet. Its "body pops" numbers were tuned on a small fighter and overreact to a big weapon,
  so read them as hints for a heavy-weapon fighter.
- If a fighter is being redone, move every old strip out of the art folder first.

## 7 and 8. Review and game

- Publish the move viewer before asking for a play test. Problems are cheaper to name there.
- Serve the game from a no-cache local server. A plain `python3 -m http.server` let the browser show old strips for
  hours after a re-pack, twice.
- Play the fighter yourself in a real match before saying it is ready: idle, one attack, the special.
- Changes to animation speed are asked for in words like "a tiny bit". Change one thing by one step, then ask.

## What it costs

| | Dagger fighter | Axe fighter |
|---|---|---|
| Design images | 4 options | 4 options + 3 edits |
| Clips for the first full version | 24 | 13 |
| Extra clips after review | 6 | 3 (all for the walk) |
| Clips used in the game | 17 | 13 |

A 15 s clip takes about 50 s to generate and about 2 minutes end to end. On the upgraded Grok account 16 videos in an
afternoon hit no limit.

## Still open

- Walks: the clean loop is an upright stroll that does not match a crouched stance. Try a taller idle, or a stance
  image that stands taller.
- A real one-hand air attack and a real shoulder tackle for the axe fighter.
- Smoke and dust effects are code-drawn placeholders.
- The smoothness check needs limits per fighter, or a measure that ignores the weapon.
