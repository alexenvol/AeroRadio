#!/usr/bin/env python3
"""Generate the first AeroRadio ATC voice demo with VoxCPM2.

Use only a voice reference whose speaker has explicitly authorized voice cloning.
Reference recordings stay on the local machine and are never copied into the repo.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import soundfile as sf
from voxcpm import VoxCPM

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audio" / "voices"
SCENARIOS = {
    "vfrfr-01": [
        "F-HABC, bonjour. Transmettez votre message.",
        "F-HABC, confirmez votre destination ou vos intentions.",
        "F-HABC, bien reçu. Restez à l'écoute.",
    ]
}
VOICE_STYLE = (
    "French-speaking male air traffic controller, calm professional radio "
    "delivery, measured pace, crisp articulation, neutral metropolitan French, "
    "natural restrained intonation, spoken over an aviation VHF radio."
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scenario", default="vfrfr-01", choices=SCENARIOS)
    parser.add_argument("--speaker", default="atc-fr-01")
    parser.add_argument("--reference-wav", type=Path)
    parser.add_argument("--reference-text", default=None)
    parser.add_argument(
        "--consent-confirmed",
        action="store_true",
        help="Confirm that the reference speaker explicitly consented to cloning and this use.",
    )
    args = parser.parse_args()

    if args.reference_wav:
        if not args.consent_confirmed:
            parser.error("--reference-wav requires --consent-confirmed.")
        if not args.reference_wav.is_file():
            parser.error("Reference WAV not found.")
        if not args.reference_text:
            parser.error("--reference-text is required with --reference-wav.")

    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
    scenario_dir = OUT / "vfr-fr" / args.scenario
    scenario_dir.mkdir(parents=True, exist_ok=True)
    items: dict[str, str] = {}

    for index, phrase in enumerate(SCENARIOS[args.scenario], start=1):
        kwargs = {
            "text": phrase if args.reference_wav else f"({VOICE_STYLE}){phrase}",
            "cfg_value": 2.0,
            "inference_timesteps": 10,
            "seed": 4100 + index,
        }
        if args.reference_wav:
            kwargs["prompt_wav_path"] = str(args.reference_wav)
            kwargs["prompt_text"] = args.reference_text

        audio = model.generate(**kwargs)
        filename = f"turn-{index:02d}.wav"
        sf.write(scenario_dir / filename, audio, model.tts_model.sample_rate)
        key = f"vfr-fr/{args.scenario}/{index}"
        items[key] = f"audio/voices/vfr-fr/{args.scenario}/{filename}"
        print(f"Generated {items[key]}")

    manifest_path = OUT / "manifest.json"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest = {"model": "OpenBMB/VoxCPM2", "items": {}}
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest.setdefault("items", {}).update(items)
    else:
        manifest["items"] = items
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Updated {manifest_path}")


if __name__ == "__main__":
    main()
