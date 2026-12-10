# Why don't giraffes faint when they bend down?

A Why Guy Short. The rendered voiceover runs 23.6 seconds (77 words), in 9:16 vertical. Timings in the table come from that render, in `audio/`.

**Why this topic:** "why animals don't…" Shorts do well on the channel. Woodpeckers got 3.3K views, and penguins and tigers each got over 1K. This one uses the same hook pattern: a familiar animal, an obvious danger and a surprising fix.

**Title options**
- Why giraffes don't faint when they drink
- Why giraffes don't pass out bending down
- A giraffe's heart weighs 25 pounds. Here's why.

## Script and B-roll

The voiceover lines are also in `lines.txt` (one beat per line), which `generate_voiceover.py` reads.

| # | Time | Voiceover | B-roll (Higgsfield prompt, 9:16) | On-screen text |
|---|---|---|---|---|
| 1 | 0.0–5.6s | A giraffe's brain sits six feet above its heart. So why doesn't it faint when it bends down to drink? | Low-angle shot of a giraffe at a savanna waterhole at golden hour. It splays its front legs and swings its long neck down to the water in one smooth motion. Cinematic, shallow depth of field. | WHY DON'T GIRAFFES FAINT? |
| 2 | 5.9–10.5s | Its twenty-five pound heart pumps at double our blood pressure, just to get blood up that neck. | X-ray style cutaway of a giraffe standing tall: a large glowing red heart in the chest pumps bright red blood up a long artery inside the neck to the head. Dark background, medical-visualization look. | 25 lb heart · 2× our blood pressure |
| 3 | 10.8–15.4s | Head goes down? Valves in its neck veins snap shut, so blood can't flood the brain. | Macro animation inside a glowing blood vessel: a row of one-way valve flaps snap closed one after another, stopping a rush of red blood cells. Clean 3D medical render, dramatic lighting. | One-way valves 🔒 |
| 4 | 15.7–21.0s | And skin wrapped tight around its legs works like compression socks, so the pressure doesn't pool in its feet. | Slow vertical close-up pan down a giraffe's leg, patterned skin in sharp detail, then a quick match cut to a person pulling on a compression sock. Natural light. | Built-in compression socks |
| 5 | 21.2–23.6s | Giraffes invented compression socks first. | Giraffe lifts its head from the waterhole and looks straight into the camera, water dripping from its mouth. Slight slow motion, golden hour. | Follow for more whys |

## Fact check

- **Head about six feet (2 m) above the heart:** the neck alone can be 6 ft long in adults.
- **Heart about 25 lb (11 kg):** the standard figure for an adult giraffe heart.
- **Blood pressure about double ours:** giraffe arterial pressure is commonly measured around twice the human level.
- **Valves in the jugular veins:** these stop blood from rushing back to the head when the giraffe lowers it.
- **Tight leg skin:** it acts like a compression stocking and keeps fluid from pooling in the legs. Physiologist Alan Hargens studied this in NASA-funded research.

Check these against a source you trust before posting, as you normally would.

## How to make it

1. **Voice (OmniVoice):** follow the steps in [Generating the voiceover](#generating-the-voiceover) below. Each beat is written to `audio/beat1.wav` … `audio/beat5.wav`, and the full track to `audio/voiceover.wav`. The script prints each beat's start and end times.
2. **B-roll (Higgsfield):** generate one 9:16 clip per row in the table, each about as long as its beat's audio. A 5-second clip covers each beat; trim beat 4 or extend it slightly, and trim beat 5 to about 2.5 seconds.
3. **Edit:** put `voiceover.wav` on the timeline, line each clip up with its beat's times, then add the on-screen text and captions.

## Generating the voiceover

```bash
pip install omnivoice soundfile numpy   # install PyTorch for your GPU first (see the OmniVoice README)

# A designed voice, with no reference clip needed:
python generate_voiceover.py

# Or use the channel's own voice, cloned from a 3–10 second clip:
python generate_voiceover.py --ref-audio my_voice.wav --ref-text "Exactly what I say in the clip."
```

Options:
- `--voice "male, low pitch, british accent"` changes the designed voice.
- `--speed` defaults to 1.1, slightly fast for Shorts.
- `--pause` sets the gap between beats; the default is 0.25 seconds.
- `--steps 16` renders faster.

To keep the voice the same in every Short, use voice cloning with the same reference clip each time.
