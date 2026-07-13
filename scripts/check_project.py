#!/usr/bin/env python3
"""Validate the Rook design scaffold; optionally enforce release assets."""

import json
import py_compile
import struct
import sys
import tempfile
from pathlib import Path
import os
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "codex-rook-pet"
EXPECTED_SIZE = (1536, 2288)


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def webp_size(path):
    data = path.read_bytes()
    assert data[:4] == b"RIFF" and data[8:12] == b"WEBP", "not WebP: {}".format(path)
    pos = 12
    while pos + 8 <= len(data):
        kind = data[pos:pos + 4]
        length = struct.unpack_from("<I", data, pos + 4)[0]
        chunk = data[pos + 8:pos + 8 + length]
        if kind == b"VP8X" and len(chunk) >= 10:
            return 1 + int.from_bytes(chunk[4:7], "little"), 1 + int.from_bytes(chunk[7:10], "little")
        if kind == b"VP8 " and len(chunk) >= 10 and chunk[3:6] == b"\x9d\x01\x2a":
            return struct.unpack_from("<H", chunk, 6)[0] & 0x3FFF, struct.unpack_from("<H", chunk, 8)[0] & 0x3FFF
        if kind == b"VP8L" and len(chunk) >= 5 and chunk[0] == 0x2F:
            bits = int.from_bytes(chunk[1:5], "little")
            return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
        pos += 8 + length + (length & 1)
    raise AssertionError("WebP dimensions not found: {}".format(path))


def main():
    release = "--release" in sys.argv[1:]
    required = [
        ROOT / ".agents/plugins/marketplace.json",
        PLUGIN / ".codex-plugin/plugin.json",
        PLUGIN / "skills/rook-pet/SKILL.md",
        PLUGIN / "scripts/rook_pet.py",
        PLUGIN / "pets/rook/pet.json",
        ROOT / "docs/CHARACTER_DESIGN.md",
        ROOT / "docs/ANIMATION_SPEC.md",
    ]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    assert not missing, "missing required files: {}".format(", ".join(missing))

    marketplace = load_json(required[0])
    assert marketplace["name"] == "codex-rook-pet"
    assert marketplace["plugins"][0]["name"] == "codex-rook-pet"

    manifest = load_json(required[1])
    assert manifest["name"] == "codex-rook-pet"
    assert manifest["skills"] == "./skills/"

    pet = load_json(PLUGIN / "pets/rook/pet.json")
    assert pet["id"] == "rook"
    assert pet["spriteVersionNumber"] == 2

    state_script = PLUGIN / "scripts/rook_pet.py"
    py_compile.compile(str(state_script), doraise=True)
    with tempfile.TemporaryDirectory() as temp:
        env = dict(os.environ, CODEX_ROOK_PET_HOME=temp)
        result = subprocess.run([sys.executable, str(state_script), "status"], check=True, capture_output=True, text=True, env=env)
        assert json.loads(result.stdout)["action"] == "status"
        assert load_json(Path(temp) / "state.json")["name"] == "Rook"

    spritesheet = PLUGIN / "pets/rook/spritesheet.webp"
    if release:
        assert spritesheet.is_file(), "release requires pets/rook/spritesheet.webp"
        assert webp_size(spritesheet) == EXPECTED_SIZE

    stage = "release" if release else "design scaffold"
    print("OK: Rook {} validated".format(stage))


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, OSError, ValueError, json.JSONDecodeError) as exc:
        print("ERROR: {}".format(exc), file=sys.stderr)
        raise SystemExit(1)
