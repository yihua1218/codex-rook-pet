# Codex Rook Pet

Rook 是一個正在設計中的 Codex v2 動畫寵物：成熟、精壯、沉著而親和的野狼獸人夥伴。

這個 repository 與 `codex-wolf-pet`／Rune 分開維護，將擁有獨立的 plugin 名稱、pet ID、狀態資料、視覺資產與發布週期。

## 目前階段

專案目前處於角色與動作設計階段，尚未包含可發布的 spritesheet，也不應視為已完成的寵物套件。

- Plugin／marketplace 骨架已建立。
- 角色工作名稱為 Rook，正式發布前仍可更名。
- Codex v2 目標規格為 `1536 × 2288`、`8 × 11`、每格 `192 × 208`。
- 視覺生成、16 向視線與最終 QA 尚待完成。

角色與動作規格位於 `docs/`。本機生成資料放在 `pet-run/`，不納入 Git。

```bash
python3 scripts/check_project.py
```

上述命令驗證設計期骨架；完成 spritesheet 後使用 `python3 scripts/check_project.py --release` 執行發布前檢查。

## 開發原則

1. `main` 保持可驗證的專案基線。
2. 視覺與角色實驗在 `feat/rook-character-design` 分支進行。
3. 不使用 Rune 的 spritesheet 充當 Rook 的暫時資產。
4. 只有完整通過 Codex v2 deterministic validation、方向語意 QA 與視覺 QA 後才發布。

專案採 [MIT License](LICENSE)。
