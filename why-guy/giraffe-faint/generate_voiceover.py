"""Generate the voiceover for a Why Guy Short with OmniVoice.

Reads one line per beat from lines.txt, renders each line separately (so every
beat has its own clip to line up with its B-roll shot), then joins them into
one voiceover.wav with a short pause between beats.

Usage:
    pip install omnivoice soundfile numpy
    # Voice design (no reference audio):
    python generate_voiceover.py
    # Clone your own voice from a 3-10 second clip and its transcript:
    python generate_voiceover.py --ref-audio my_voice.wav --ref-text "What I say in the clip."
"""

import argparse
from pathlib import Path

import numpy as np
import soundfile as sf
import torch
from omnivoice import OmniVoice

SAMPLE_RATE = 24000
HERE = Path(__file__).parent


def pick_device() -> tuple[str, torch.dtype]:
    if torch.cuda.is_available():
        return "cuda:0", torch.float16
    if torch.backends.mps.is_available():
        return "mps", torch.float16
    return "cpu", torch.float32


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lines", default=HERE / "lines.txt", type=Path)
    parser.add_argument("--out-dir", default=HERE / "audio", type=Path)
    parser.add_argument("--voice", default="male, low pitch, american accent",
                        help="Voice design attributes, used when no reference audio is given.")
    parser.add_argument("--ref-audio", help="3-10 second clip of the voice to clone.")
    parser.add_argument("--ref-text", help="Transcript of --ref-audio (optional; Whisper fills it in).")
    parser.add_argument("--speed", type=float, default=1.1, help="Shorts pacing: a little faster than normal.")
    parser.add_argument("--pause", type=float, default=0.25, help="Seconds of silence between beats.")
    parser.add_argument("--steps", type=int, default=32, help="Diffusion steps; 16 is faster.")
    args = parser.parse_args()

    lines = [l.strip() for l in args.lines.read_text().splitlines() if l.strip()]
    device, dtype = pick_device()
    print(f"Loading OmniVoice on {device}...")
    model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map=device, dtype=dtype)

    voice_kwargs = {}
    if args.ref_audio:
        prompt = model.create_voice_clone_prompt(ref_audio=args.ref_audio, ref_text=args.ref_text)
        voice_kwargs["voice_clone_prompt"] = prompt
    else:
        voice_kwargs["instruct"] = args.voice

    args.out_dir.mkdir(parents=True, exist_ok=True)
    gap = np.zeros(int(args.pause * SAMPLE_RATE), dtype=np.float32)
    pieces, t = [], 0.0
    for i, text in enumerate(lines, 1):
        audio = model.generate(text=text, speed=args.speed, num_step=args.steps, **voice_kwargs)[0]
        audio = np.asarray(audio, dtype=np.float32)
        sf.write(args.out_dir / f"beat{i}.wav", audio, SAMPLE_RATE)
        length = len(audio) / SAMPLE_RATE
        print(f"beat {i}: {t:5.2f}s -> {t + length:5.2f}s  {text}")
        pieces += [audio, gap]
        t += length + args.pause

    full = np.concatenate(pieces[:-1])
    sf.write(args.out_dir / "voiceover.wav", full, SAMPLE_RATE)
    print(f"Wrote {args.out_dir / 'voiceover.wav'} ({len(full) / SAMPLE_RATE:.1f}s)")


if __name__ == "__main__":
    main()
