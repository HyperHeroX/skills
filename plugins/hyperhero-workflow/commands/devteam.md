---
name: devteam
description: 啟動 devteam，規劃新功能或承接已核准的研發施工包
argument-hint: "功能、施工包或已授權的工作範圍"
disable-model-invocation: true
---

# 啟動 devteam

依 [devteam 技能](../skills/devteam/SKILL.md) 執行本次請求。已有狀態時先核對任務與來源。相同任務從原 change 續作。保留其他進行中工作的狀態。

- `/devteam 規劃訂單通知` 交付規劃並返回。
- `/devteam 執行已核准的 TASK-007` 先依[研發施工包交接規則](../references/rd-handoff.md)核對適用的規格版本、卡號、驗收與授權，再完成該卡。
- 授權涵蓋完整專案時，以十一階段手冊執行並依實測結果回報。

Step -1 的工程合約與 Step 0 的設定核對依技能入口辦理。使用者可用 `status` 查詢、`pause` 暫停、`/devteam-continue` 續作或 `/devteam-reset` 重設。
