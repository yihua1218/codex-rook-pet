# Codex Rook Pet

Rook 是一個 Codex v2 動畫寵物：成熟、精壯、沉著而親和的野狼獸人健身夥伴。

這個 repository 與 `codex-wolf-pet`／Rune 分開維護，將擁有獨立的 plugin 名稱、pet ID、狀態資料、視覺資產與發布週期。

## 動畫特色

- 上半身造型搭配短褲：壺鈴、啞鈴、彎舉桿與健身等待動作。
- 深炭色與銅色角力服：角力側移、深蹲跳、阻力帶及姿勢檢查。
- 完整 16 向視線循環，肩膀以下維持穩定站姿。
- Codex v2 spritesheet：`1536 × 2288`、`8 × 11`、每格 `192 × 208`。

角色與動作規格位於 `docs/`。本機生成資料放在 `pet-run/`，不納入 Git。

```bash
python3 scripts/check_project.py
```

發布前請使用 `python3 scripts/check_project.py --release` 執行完整檢查。

## 開發原則

1. `main` 保持可驗證的專案基線。
2. 視覺與角色實驗在 `feat/rook-character-design` 分支進行。
3. 不使用 Rune 的 spritesheet 充當 Rook 的暫時資產。
4. 只有完整通過 Codex v2 deterministic validation、方向語意 QA 與視覺 QA 後才發布。

專案採 [MIT License](LICENSE)。
