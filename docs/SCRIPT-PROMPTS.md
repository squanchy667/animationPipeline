# Script prompts: video prompts written to the second

An optional way to write the **video prompt**. Instead of one sentence ("she swings her sword"), the prompt is a
short script: every second of the clip has one job. It was tested on Grok Imagine (image-to-video, 720p) over about
20 clips of one character and gave three things the one-sentence prompts did not:

- **Several animations from one generation.** A 15 s clip holds a whole chain (three attacks, or knockdown + lying +
  get-up), so a move list needs far fewer generations.
- **Sharp frames where you need them.** Each action ends in a frozen pose, so there is an unblurred frame to pick.
- **Animations that join.** The frozen pose after one action is the first frame of the next, so the picked
  animations connect without a jump.

Nothing here changes the pipeline: a script's prompt is just the text you give the provider in the video step.

## The rules
1. **One clip = one action, or one chain that belongs together** (a three-hit combo; crouch down, hold, stand up;
   knockdown, lie, get up). Unrelated actions in one clip gave wrong directions and camera-facing poses.
2. **Fixed beats.** Write the time into the prompt: `Second 0 to 1: ... Second 1 to 2: ...`. One job per beat.
   A clip is not crowded as long as each action gets its own wind-up second, action second and frozen second.
3. **Hold poses.** "He freezes with the blade low beside his hip" gives clean frames. Fast motion gives blur.
4. **Name the first and last pose.** Start in the stance of the pose image and end in it, so every animation
   starts and ends in the same pose.
5. **One LOCK block per character.** A fixed last paragraph, identical in every prompt for that character: camera,
   facing, position, outfit list, background, banned effects. Keep it in one file and never edit it per clip.
6. **Yes/no checks.** Each script lists what the finished clip must show. One "no" = regenerate, with the failed
   check added to the prompt as a sentence.

## Keeping the character the same size in every clip
- Start every clip of a character from the **same** pose image post, with the same resolution and aspect.
- The LOCK block forbids camera moves, zoom and turning to the camera.
- Compare the first and last frame of each new clip with the pose image (body height, feet position). A clip that
  ends at another size or spot is regenerated, not rescaled.

## Getting more out of each clip
A 15 s clip cut at 12 fps is 180 frames and an animation needs 4 to 10, so most frames are spare.
- **Play it backwards.** A wind-up reversed is a recovery. Crouching down reversed is standing up. Walking forward
  reversed is walking back.
- **Borrow poses.** A frozen pose in one clip can start or end an animation from another clip.
- **Note the spares.** Unused good poses are worth listing; later animations can use them.

## Wording that worked, and what it fixed
| Problem in the clip | Wording that fixed it |
|---|---|
| Character turns to face the camera in a final pose | "seen from the side, his nose pointing at the right edge of the frame"; avoid "arms spread wide" (in side view that means toward the camera) |
| Chest opens to the camera in a wind-up | LOCK: "his torso stays side-on and he never opens his chest toward the camera" |
| Jump leaves the top of the frame | "one small hop; his feet rise only to knee height; his head never comes near the top of the frame" |
| A second hand or person appears in grab / throw clips | "He is alone." at the start, and describe the grab as a reach into empty air |
| Prop changes length between frames | LOCK: name the prop and its size ("two short daggers that stay the same short length and stay visible in his hands") |
| Trails, sparks, dust drawn on fast frames | LOCK: "No motion trails, no speed lines, no sparks, no glow, no dust, no impact effects." (still appears on a few frames: skip those when picking) |
| Character drifts across the frame | "on the spot" in the beat, and "He stays in the centre of the frame" in LOCK |
| Unclear count ("a flurry of slashes") | State the number and pace: "six clear slashes, one per second", and end with "Exactly three hits." |

## Printing a prompt
Keep scripts in `characters/<char>/scripts/` (one `.md` per clip, plus `_LOCK.md`), then:

    python pipeline/script_prompt.py <char> <clip>

prints the script's `## Prompt` section followed by the LOCK block, as one paragraph ready to paste.
Lines in the Prompt section that start with `_` are notes and are not sent.

## Template
See `docs/examples/` for a filled-in script and LOCK file.

    # <Character>: <clip name>  (clip `<clip>`)

    | | |
    |---|---|
    | Gives | <animations this clip is cut into, with frames wanted for each> |
    | Start image | <the character's pose image> |
    | End pose | <name> |
    | Clip | <6, 10 or 15> s, 720p |

    ## Timeline
    | Time | What the body does | Frames to pick |
    |---|---|---|
    | 0-1 s | Holds the stance. | none (settle) |
    | 1-2 s | ... | A1, A2 |

    ## Prompt
    <one paragraph built from the timeline, with the seconds written in>

    ## Checks
    - [ ] ...
