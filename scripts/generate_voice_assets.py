#!/usr/bin/env python3
"""Generate AeroRadio controller voices with VoxCPM2 from an explicitly consented reference.

Reference recordings stay local. Never commit the reference WAV or generated personal
voice assets to the public repository without separate, explicit publication consent.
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
MODES = ("vfr-fr", "vfr-en", "ifr-fr", "ifr-en")
CONTROLLER_STYLES = {
    "vfr-fr": "French-speaking air traffic controller, same speaker identity as the reference, firm but calm, direct and rhythmic delivery, clear French aviation radio diction.",
    "ifr-fr": "French-speaking air traffic controller, same speaker identity as the reference, firm, precise and measured delivery, clear French aviation radio diction.",
    "vfr-en": "English-speaking air traffic controller, same speaker identity as the reference, firm but calm, direct and rhythmic delivery, clear standard aviation English radio diction.",
    "ifr-en": "English-speaking air traffic controller, same speaker identity as the reference, firm, precise and measured delivery, clear standard aviation English radio diction.",
}


def slug(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9_-]+", "-", value.strip()).strip("-")
    if not value:
        raise ValueError("The output key must contain letters or numbers.")
    return value


def all_controller_lines() -> list[tuple[str, str, list[str]]]:
    source = (ROOT / "data" / "scenarios.js").read_text(encoding="utf-8")
    mode_matches = list(re.finditer(r'"(vfr-fr|vfr-en|ifr-fr|ifr-en)"\s*:\s*\[', source))
    result: list[tuple[str, str, list[str]]] = []
    for position, match in enumerate(mode_matches):
        mode = match.group(1)
        end = mode_matches[position + 1].start() if position + 1 < len(mode_matches) else source.rfind("\n]")
        section = source[match.end():end]
        scenarios = re.finditer(r'\{id:"([^"]+)"[\s\S]*?turns:\[([\s\S]*?)\]\}', section)
        for scenario in scenarios:
            scenario_id, turns_block = scenario.groups()
            lines = re.findall(r'controller:"((?:\\.|[^"\\])*)"', turns_block)
            lines = [bytes(line, "utf-8").decode("unicode_escape") for line in lines]
            if lines:
                result.append((mode, scenario_id, lines))
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scenario", default="vfrfr-01")
    parser.add_argument("--language", default="vfr-fr", choices=MODES)
    parser.add_argument("--text", action="append", help="Sentence to synthesize; repeat for several lines.")
    parser.add_argument("--all-scenarios", action="store_true", help="Generate every controller line in data/scenarios.js.")
    parser.add_argument("--reference-wav", type=Path, required=True, help="Local WAV of the speaker who authorized this voice cloning.")
    parser.add_argument("--reference-text", help="Exact transcript of the reference WAV; optional.")
    parser.add_argument("--style", help="Optional delivery direction overriding the controller preset.")
    parser.add_argument("--consent-confirmed", action="store_true")
    args = parser.parse_args()

    if not args.consent_confirmed:
        parser.error("--reference-wav requires --consent-confirmed.")
    if not args.reference_wav.is_file():
        parser.error("Reference WAV not found.")
    if args.reference_text and not args.reference_text.strip():
        parser.error("--reference-text cannot be empty.")
    if args.all_scenarios and args.text:
        parser.error("--all-scenarios cannot be combined with --text.")

    if args.all_scenarios:
        jobs = all_controller_lines()
        if not jobs:
            parser.error("No controller lines were found in data/scenarios.js.")
    else:
        lines = args.text or [
            "F-HABC, bonjour. Transmettez votre message.",
            "F-HABC, confirmez votre destination ou vos intentions.",
            "F-HABC, bien reçu. Restez à l'écoute.",
        ]
        if any(not line.strip() for line in lines):
            parser.error("Every --text value must contain a sentence.")
        jobs = [(args.language, args.scenario, lines)]

    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
    manifest_path = OUT / "manifest.json"
    manifest = {"model": "OpenBMB/VoxCPM2", "items": {}}
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest.setdefault("items", {})

    for language, scenario, lines in jobs:
        scenario_dir = OUT / language / slug(scenario)
        scenario_dir.mkdir(parents=True, exist_ok=True)
        for index, phrase in enumerate(lines, start=1):
            instruction = args.style or CONTROLLER_STYLES[language]
            kwargs = {
                "text": f"({instruction}){phrase}",
                "cfg_value": 2.0,
                "inference_timesteps": 10,
                "seed": 4100 + index,
                "reference_wav_path": str(args.reference_wav.resolve()),
            }
            if args.reference_text:
                kwargs["prompt_wav_path"] = str(args.reference_wav.resolve())
                kwargs["prompt_text"] = args.reference_text
            audio = model.generate(**kwargs)
            filename = f"turn-{index:02d}.wav"
            relative_path = Path("audio/voices") / language / slug(scenario) / filename
            sf.write(ROOT / relative_path, audio, model.tts_model.sample_rate)
            key = f"{language}/{scenario}/{index}"
            manifest["items"][key] = relative_path.as_posix()
            print(f"Generated {relative_path}")

    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Updated {manifest_path}")


if __name__ == "__main__":
    main()
