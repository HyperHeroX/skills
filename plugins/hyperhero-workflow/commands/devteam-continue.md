---
name: devteam-continue
description: 核對保存的版本、授權範圍與 OpenSpec change，續作同一個 devteam 任務
disable-model-invocation: true
---

# 從工作紀錄續作

先讀 `docs/.devteam/status.json` 與 [devteam 的續作規則](../skills/devteam/SKILL.md)。找不到紀錄時回報現況。已完成的範圍直接回報結果。舊版紀錄以原任務、核准來源與 change 重建必要欄位，保留既有進度。

1. 重新核對 v4.4 工程基線及當次授權。研發案依[交接規則](../references/rd-handoff.md)核對固定版本、卡號、change 與原始驗收條件。若核准依據彼此一致而舊 change 誤寫或漏列條件，按原文校正本卡與測試後續作，記錄修正依據。變更原始需求須經核准。
2. 依 [config-sync](../skills/devteam-config-sync/SKILL.md) 核對設定，再依 [OpenSpec](../references/openspec-integration.md) 找到同一個 change 的下一個未完成項目。
3. 斷路器開啟時，核對停工原因與使用者的恢復指示。未解的規格衝突仍須核准人裁決。只在原授權範圍內恢復。結束時記錄實際完成的位置與證據。
