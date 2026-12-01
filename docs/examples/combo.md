# Example: three-hit sword combo  (clip `combo`)

| | |
|---|---|
| Gives | Hit 1 (6 frames), Hit 2 (6 frames), Hit 3 (8 frames) |
| Start image | the character's stance image |
| End pose | stance |
| Clip | 15 s, 720p |

## Timeline
| Time | What the body does | Frames to pick |
|---|---|---|
| 0-1 s | Holds the stance. | none (settle) |
| 1-2 s | Pulls the sword back to the shoulder, elbow high. | hit 1: 1, 2 |
| 2-3 s | Hit 1: slashes forward at chest height, arm fully extended. | hit 1: 3 |
| 3-4 s | Freezes with the sword low beside the back hip. | hit 1: 4-6, and hit 2: 1 |
| 4-5 s | Raises the sword above the head with both hands. | hit 2: 2 |
| 5-6 s | Hit 2: cuts straight down, stepping the back foot up. | hit 2: 3 |
| 6-7 s | Freezes with the sword low in front. | hit 2: 4-6, and hit 3: 1 |
| 7-8 s | Coils: torso twisted away, sword at the back hip, knees bent deep. | hit 3: 2 |
| 8-10 s | Hit 3: one full spin on the front foot, sword held out at chest height. | hit 3: 3-5 |
| 10-11 s | Freezes facing right with the sword extended forward. | hit 3: 6 |
| 11-13 s | Straightens up into the guard. | hit 3: 7, 8 |
| 13-15 s | Holds the stance. | none |

## Prompt
A 15 second clip of a three hit sword combo, performed slowly with a frozen pause after each hit. Second 0 to 1: she holds her fighting stance. Second 1 to 2: she pulls her sword back to her shoulder, elbow high. Second 2 to 3: first hit, she slashes the sword forward across her body at chest height with the arm fully extended in front of her. Second 3 to 4: she freezes with the sword low beside her back hip. Second 4 to 5: she raises the sword above her head with both hands. Second 5 to 6: second hit, she cuts straight down, stepping her back foot up. Second 6 to 7: she freezes with the sword low in front of her. Second 7 to 8: she coils, twisting her torso away with the sword at her back hip and knees bent deep. Second 8 to 10: third hit, one full spin on her front foot with the sword held out at chest height. Second 10 to 11: she freezes facing right with the sword extended forward. Second 11 to 13: she straightens up into her guard. Second 13 to 15: she holds her fighting stance. Exactly three hits.

_Sent with the LOCK block added: `python pipeline/script_prompt.py <char> combo`_

## Checks
- [ ] Exactly three hits, in this order
- [ ] A frozen pose after each hit, with a sharp frame
- [ ] Faces right in every frame; chest never turned to the camera (the spin excepted)
- [ ] Feet end where they started
- [ ] Head, feet and sword inside the frame in every frame
- [ ] No trails, sparks or dust drawn
- [ ] Outfit and sword unchanged from the start image
