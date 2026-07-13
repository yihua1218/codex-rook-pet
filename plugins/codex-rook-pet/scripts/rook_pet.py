#!/usr/bin/env python3
"""Dependency-free persistent state engine for Rook."""

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

STATE_DIR = Path(os.environ.get("CODEX_ROOK_PET_HOME", Path.home() / ".codex" / "rook-pet"))
STATE_FILE = STATE_DIR / "state.json"

DEFAULT = {
    "name": "Rook",
    "mood": 68,
    "energy": 82,
    "hunger": 70,
    "bond": 1,
    "training_sessions": 0,
    "code_tasks": 0,
    "last_seen": None,
}


def clamp(value):
    return max(0, min(100, int(value)))


def load():
    try:
        state = {**DEFAULT, **json.loads(STATE_FILE.read_text())}
    except (OSError, ValueError, TypeError):
        state = DEFAULT.copy()
    if state.get("last_seen"):
        try:
            then = datetime.fromisoformat(state["last_seen"])
            hours = max(0, (datetime.now(timezone.utc) - then).total_seconds() / 3600)
            state["hunger"] = clamp(state["hunger"] - min(35, hours * 1.5))
            state["energy"] = clamp(state["energy"] + min(18, hours * 0.8))
        except (ValueError, TypeError):
            pass
    return state


def save(state):
    state["last_seen"] = datetime.now(timezone.utc).isoformat()
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    temp = STATE_FILE.with_suffix(".tmp")
    temp.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n")
    temp.replace(STATE_FILE)


def mood_label(state):
    if state["energy"] < 25:
        return "疲倦"
    if state["hunger"] < 25:
        return "肚子餓"
    if state["mood"] >= 80:
        return "愉快"
    if state["mood"] >= 50:
        return "沉穩"
    return "低落"


def main():
    action = sys.argv[1] if len(sys.argv) > 1 else "status"
    state = load()
    messages = {"status": "Rook 轉動一側狼耳，沉靜地把目光放到你身上。"}

    if action == "feed":
        state["hunger"] = clamp(state["hunger"] + 30)
        state["mood"] = clamp(state["mood"] + 7)
        state["bond"] += 1
        messages[action] = "Rook 雙手接過食物，琥珀色眼睛帶著安靜的謝意。"
    elif action == "train":
        state["mood"] = clamp(state["mood"] + 16)
        state["energy"] = clamp(state["energy"] - 16)
        state["hunger"] = clamp(state["hunger"] - 10)
        state["bond"] += 2
        state["training_sessions"] += 1
        messages[action] = "Rook 活動肩背完成一組俐落訓練，收勢後先確認你是否跟得上。"
    elif action == "rest":
        state["energy"] = clamp(state["energy"] + 40)
        state["mood"] = clamp(state["mood"] + 5)
        messages[action] = "Rook 緩慢伸展後坐下，將厚實的尾巴安穩收在腳邊。"
    elif action == "code":
        state["energy"] = clamp(state["energy"] - 10)
        state["hunger"] = clamp(state["hunger"] - 7)
        state["mood"] = clamp(state["mood"] + 11)
        state["bond"] += 3
        state["code_tasks"] += 1
        messages[action] = "任務完成；Rook 仔細看過結果，露出一個克制而肯定的微笑。"
    elif action == "rename":
        if len(sys.argv) < 3 or not sys.argv[2].strip():
            raise SystemExit("rename requires a non-empty name")
        state["name"] = sys.argv[2].strip()[:32]
        state["bond"] += 1
        messages[action] = "野狼低聲複誦新名字，鄭重地接受了它：{}。".format(state["name"])
    elif action != "status":
        raise SystemExit("action must be status, feed, train, rest, code, or rename")

    save(state)
    print(json.dumps({"action": action, "message": messages[action], "state": state, "mood_label": mood_label(state)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
