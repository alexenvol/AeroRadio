#!/usr/bin/env python3
"""Generate arbitrary AeroRadio radio lines with a consistent VoxCPM2 voice.

Only use reference recordings whose speaker explicitly authorized cloning
and this use. Reference audio remains local and is never copied to the repo.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import soundfile as sf
from voxcpm import VoxCPM

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audio" / "voices"
DEFAULT_LINES = [
    "F-HABC, bonjour. Transmettez votre message.",
    "F-HABC, confirmez votre destination ou vos intentions.",
    "F-HABC, bien reçu. Restez à l'écoute.",
]
VOICE_STYLES = {
    "vfr-fr": "French-speaking male air traffic controller, calm and professional, natural metropolitan French accent, clear radio diction, measured pace, restrained intonation, aviation VHF communication.",
    "ifr-fr": "French-speaking male air traffic controller, calm and professional, natural metropolitan French accent, precise clear radio diction, measured pace, restrained intonation, aviation VHF communication.",
    "vfr-en": "English-speaking male air traffic controller, calm and professional, clear standard aviation English, measured pace, restrained intonation, natural VHF radio communication.",
    "ifr-en": "English-speaking male air traffic controller, calm and professional, precise standard aviation English, measured pace, restrained intonation, natural VHF radio communication.",
}


def slug(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9_-]+", "-", value.strip()).strip("-")
    if not value:
        raise ValueError("The output key must contain letters or numbers.")
    return value


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scenario", default="vfrfr-01")
    parser.add_argument("--language", default="vfr-fr", choices=["vfr-fr", "vfr-en", "ifr-fr", "ifr-en"])
    parser.add_argument("--speaker", default="atc-fr-01")
    parser.add_argument("--text", action="append", help="Any sentence to synthesize. Repeat to generate several lines.")
    parser.add_argument("--key", help="Manifest key suffix for a single custom sentence.")
    parser.add_argument("--reference-wav", type=Path, help="Consented voice sample used to keep the same speaker identity.")
    parser.add_argument("--reference-text", help="Exact transcript of the reference sample; enables the higher-fidelity prompt mode.")
    parser.add_argument("--style", help="Optional delivery direction, e.g. 'slightly slower, reassuring tone'.")
    parser.add_argument("--consent-confirmed", action="store_true")
    args = parser.parse_args()

    if args.reference_wav:
        if not args.consent_confirmed:
            parser.error("--reference-wav requires --consent-confirmed.")
        if not args.reference_wav.is_file():
            parser.error("Reference WAV not found.")
    if args.reference_text and not args.reference_wav:
        parser.error("--reference-text requires --reference-wav.")

    lines = args.text or DEFAULT_LINES
    if any(not line.strip() for line in lines):
        parser.error("Every --text value must contain a sentence.")

    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
    scenario_dir = OUT / args.language / slug(args.scenario)
    scenario_dir.mkdir(parents=True, exist_ok=True)
    items: dict[str, str] = {}

    for index, phrase in enumerate(lines, start=1):
        instruction = args.style or VOICE_STYLES[args.language]
        text = f"({instruction}){phrase}" if instruction else phrase
        kwargs = {
            "text": text,
            "cfg_value": 2.0,
            "inference_timesteps": 10,
            "seed": 4100 + index,
        }
        if args.reference_wav:
            kwargs["reference_wav_path"] = str(args.reference_wav)
            if args.reference_text:
                kwargs["prompt_wav_path"] = str(args.reference_wav)
                kwargs["prompt_text"] = args.reference_text

        audio = model.generate(**kwargs)
        filename = f"turn-{index:02d}.wav"
        relative_path = Path("audio/voices") / args.language / slug(args.scenario) / filename
        sf.write(ROOT / relative_path, audio, model.tts_model.sample_rate)
        key_suffix = slug(args.key) if args.key and len(lines) == 1 else str(index)
        key = f"{args.language}/{args.scenario}/{key_suffix}"
        items[key] = relative_path.as_posix()
        print(f"Generated {relative_path}")

    manifest_path = OUT / "manifest.json"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest = {"model": "OpenBMB/VoxCPM2", "items": {}}
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest.setdefault("items", {}).update(items)
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\\n",
        encoding="utf-8",
    )
    print(f"Updated {manifest_path}")


if __name__ == "__main__":
    main()
