---
name: devteam-config-sync
description: 在 devteam 啟動、續作或明確要求同步設定時，核對專案中的 devteam 規則區塊，於授權範圍內更新官方範本。
license: MIT
metadata:
  author: HyperHeroX
  version: "1.1"
  priority: HIGH
  runBefore:
    - devteam
    - devteam-continue
---

# 同步 devteam 規則

先完成 devteam 的來源與權限核對。讀取[官方規則範本](../../references/config-injection/agents-md-injection.md)。專案允許寫入設定時，在下列各組位置中沿用第一個已存在的檔案。如需新建，使用各組首選位置。

- 專案規則依序查找 `AGENTS.md`、`.github/AGENTS.md`、`claude/AGENTS.md`。
- Copilot 規則依序查找 `.github/copilot-instructions.md`、`copilot-instructions.md`。

僅調整 `<!-- DEVTEAM-RULES-START v1.1 -->` 與 `<!-- DEVTEAM-RULES-END -->` 界定的官方區塊。缺少區塊時在檔尾另起一段加入。已與範本一致時直接沿用。正式 v1.0 區塊可自動升級。核對方式為將含起訖標記的區塊轉 LF、去除頭尾空白，以 UTF-8 計算 SHA-256，原版值為 `21b07576e944e6d103f1fce9f8832aeb21aa07fb24072f7c12137fb1a238c7b3`。

保留區塊外文字、原編碼及換行。遇專案自訂版、內容經手動修改、多組或破損標記，保留原內容並列出差異。唯讀、路徑受保護或超出施工包時，直接從技能使用適用的規則，註記設定同步狀態。若既有規則與任務的實際授權相衝突，停止受影響的寫入並回報。
