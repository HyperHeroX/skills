---
name: devteam
description: 依研發施工包或新需求組織角色分工、任務與驗收，支援單卡、規劃交付、完整十一階段開發及中斷續作。以 OpenSpec 與持久化狀態追蹤同一任務。
---

# devteam 開發團隊工作流程

`/devteam <功能或施工包>` 啟動，`/devteam-continue` 從現有狀態續作。先確認本次授權的工作及停止位置。可按角色處理同一張卡。代理數量依使用者授權與環境能力決定。

## Step -1　核對來源與工程契約

1. 讀取 [v4.4 整合契約](../../references/ai-agent-development-standard-v4.4-integration.md)，依其順序載入不可變基線、兩份 Always-on Profile、專案保護政策、生命週期、Task Contract、Security Invariants 與適用 Profile。工程基線為 `4.4.0`，雜湊為 `77478e2a918e6dc7984f79534abcd5415cdbb07bb2c7de2346aceb03e5484f4f`。57 項強制需求保留原文條件與證據義務。
2. **已指定研發案或有與本卡相符的交接紀錄**時，先讀根目錄 `INTENT.md` 或等效入口，執行[研發施工包交接規則](../../references/rd-handoff.md)。確認核准紀錄、可重取的研發版本、業務需求原文、`contracts/`、施工包與可寫範圍。寫下使用者達成的結果和可揭露偏差的反例。缺少必要依據時交付差異供裁決。
3. **全新需求**依[十一階段工作手冊](../../references/workflow.md)的角色順序蒐集需求與規劃。已有核准成果的階段可逐項引用與核對。保留尚待釐清的部分。舊版一般專案沿用原有任務，不必建立研發目錄。
4. 在 preflight 記下任務編號、生命週期、風險、直接／間接 Requirement IDs、原文條件、權限與信任邊界、可用模組、設計決策、允許／禁止路徑、測試、審查、掃描、監測與回滾。必要條件無法核實時維持 `blocked`，列出需裁決的事項。

指定 Gate 3 時，依[系統分析技能](../system-analysis-doc-set/SKILL.md)盤點前後端與審查原型。指定 Gate 4 時，依[開發計劃技能](../intent-driven-dev-plan/SKILL.md)凍結垂直施工包。交接時沿用[共用欄位及證據分類](../system-analysis-doc-set/references/agent-handoff.md)，依本次授權停止。

## Step 0　設定與工作狀態

執行 [devteam-config-sync](../devteam-config-sync/SKILL.md) 核對專案設定。適用的寫入依本卡允許路徑辦理。規劃檢視或唯讀任務可直接使用本技能的規則。依[狀態範本](../../references/StateTemplate/)在允許的工作流程目錄維護 `docs/.devteam/status.json`、`session_history.md`、`progress_tracker.md` 與 `circuit_breaker.json`。若工作必要寫入與授權範圍衝突，先交回差異。

## 工作與交付邊界

| 呼叫情境 | 行為與交付 |
| --- | --- |
| 只要規劃，含由 AutoDEV 呼叫 | 角色 1–6 核對或補齊當次規劃。傳回任務、來源、範圍、驗收與待裁決事項，將控制權交還呼叫端。 |
| 已核准的研發施工包 | 以施工包為任務單位，沿用已核准的需求、架構、設計與角色成果。一卡一個 OpenSpec change。後端、前端與 QA 在同卡內分工，依上游指定順序完成端到端結果。下一卡以本次授權為準。 |
| 全案開發 | 依序執行角色 1–6（需求、架構、分析、計劃、資料庫、任務拆解）、7–8（後端、前端）、9–11（測試、修正、CI/CD）。只有全案與部署均在授權範圍時才走到環境發佈。 |

實作前確認有 active change，沿用 [OpenSpec 生命週期](../../references/openspec-integration.md)。依專案可用的工具探索程式碼，優先使用 Serena。使用所在環境提供的回報管道。採用專案核准的瀏覽器、設計規範與格式。每個里程碑寫入狀態與同版證據。

## 續作、停止與完成

- 在可寫的工作狀態中，以 `execution_scope` 記下本次授權的工作、卡號與終點，`scope_status` 紀錄本次工作的狀態。唯讀檢視直接回報。
- 新對話先讀 `status.json`、目前 change 與原始授權。研發承接須核對 `project_handoff` 中的來源、固定版本、卡號與 change。舊紀錄依交接規則還原。查找待辦項目可判定進度，工作範圍由已授權的卡決定。
- 原文、契約、授權或證據有實質衝突時保留 `blocked`、原因與待裁決問題。依[斷路器門檻](../../references/circuit_breaker.json)處理連續無進展或重複錯誤，觸發時暫停並保存現況。恢復前核對阻塞原因與裁決，單純續作沿用原授權。
- 有適用的建置、測試、獨立 Review、Scan、Conformance 證據後，才可將已驗證範圍標記完成。實作者不得核准自己的成果。規劃完成或單卡歸檔即交回該次成果。`exit_signal`、`STEPS_COMPLETED: 11/11` 及 `devteam_COMPLETE` 屬於全案完成協定。其餘項目依實際狀態報告。
- 受阻、暫停或只完成當次範圍時，分別記錄 `BLOCKED`、`PAUSED` 或 `SCOPE_COMPLETE`。若有啟用 Stop hook，依[狀態輸出格式](../../references/commands.md)結束本次迴圈，保留未完任務。
- 進度查詢、暫停、重設等操作見[命令參考](../../references/commands.md)。僅在授權執行完整迴圈時使用[可選的 Stop hook](../../references/hooks.md)。
