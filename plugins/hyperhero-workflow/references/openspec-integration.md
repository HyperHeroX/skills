# OpenSpec 任務與續作

本外掛採用 OpenSpec 生命週期。依所在專案已設定的規格目錄、可用技能與 CLI 選擇操作方式。保留同一張卡與同一個 change 的對應。

## 先找既有 change

- 以卡號、專案需求編號及狀態紀錄查找進行中及已歸檔的 change。進行中的沿用原目錄續作。已歸檔且證據有效時回報結果。若確有新需求，依本次授權另立變更。多個候選無法判別時先釐清。
- 若來自核准研發案，依[研發交接規則](rd-handoff.md)記錄專案版本、施工包、需求原文與驗收反例。全新需求沿用 devteam 已核對的任務卡。草稿、聊天摘要與測試程式均不能自行改寫核准條件。

## 選擇執行方式

1. **已安裝對應技能**時，使用 `openspec-new-change`、`openspec-continue-change` 或 `openspec-ff-change`、`openspec-apply-change`、`openspec-verify-change` 與 `openspec-archive-change` 的適用操作。續作可使用 `openspec-session-resume`。依執行環境辨識命名空間。
2. **具備 CLI** 時，先用 `openspec --version` 及 `openspec --help` 核對當地版本支援的建立、查詢、驗證、歸檔指令，再看子命令說明。IDE 的斜線命令與代理工作步驟不能直接當作 shell 指令。CLI 的規格格式驗證僅證明文件結構有效。
3. **檔案方式**沿用專案現有 OpenSpec 位置。全新且未設定的專案可用 `docs/openspec/changes/<change-id>/`。只有使用者授權時才安裝工具或初始化專案。

| 階段 | 所有執行方式都要保留的結果 |
| --- | --- |
| new、continue 或 ff | `proposal.md` 記意圖與來源，`specs/` 記行為及案例，`design.md` 記設計決策，`tasks.md` 記可驗證的工作與範圍。 |
| apply | 在 active change 下，依本卡的契約與允許路徑實作，保留進度。 |
| verify | 獨立驗證者對照原始需求、實作與同版證據。從實際入口重跑關鍵正反例。必要證據缺漏保留未驗或阻塞。 |
| archive | 核對所有適用條件與歸檔權限，依現有流程歸檔並同步規格。純檔案模式可用 `docs/openspec/archived/<change-id>/`。保留證據與原始交接來源。 |

新對話先讀取 `docs/.devteam/status.json`、原任務與對應 change，再決定尚待完成的步驟。下一張卡及部署階段依已授權範圍執行。
