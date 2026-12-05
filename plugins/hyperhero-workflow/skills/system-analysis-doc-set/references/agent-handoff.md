# AI 工程交接

各工具從同一份需求原文、固定版本、驗收案例及目前授權取值。CoWork 的人類說明使用臺灣繁體中文，程式碼識別字、錯誤碼與契約值保留原文。先寫條件，再寫執行者、動作與可觀察結果。一句承載一個主要動作，同一術語固定一個意思。逐一回查「必須／可／若／除非」、數量、時間、角色及例外。例：「僅租戶管理者可在七天內重試」須完整保留角色與期限。

本機開發工具在各自的專案入口指向同一份 `INTENT.md`、工作卡與核准版本。多代理交接以相同欄位交換狀態。保留既有的 `execution_scope`、`scope_status`、`project_handoff` 與一卡一個 OpenSpec change。舊案可從等效紀錄匯出。範例中的編號及案例僅作格式示範。

## 欄位

| 欄位 | 內容 |
| --- | --- |
| `work_id`、`categories` | 專案中穩定的工作編號，以及[分類](work-catalog.md)。 |
| `source_revision`、`requirements`、`contract_refs` | 可重取的核准版本、需求編號與原文位置，以及設計、API、資料或上游契約錨點。 |
| `source_approval_ref`、`effect` | 上游核准紀錄位置；影響分為 `business_write`、`read`、`local` 或 `internal`。業務寫入的 `write_contract` 含 `operation_ref`、`authorization_ref` 及 `persistence_ref`，分別連到操作、伺服器授權與持久化契約。 |
| `actor`、`condition`、`action`、`expected`、`counterexample` | 誰在什麼條件下做何操作、應看見什麼，以及哪個斷言能揭露錯誤。 |
| `owner`、`reviewer` | 負責人與獨立驗證者。結案時以專案指派的不同身分記錄。 |
| `stage`、`scope_status` | `gate3`、`gate4` 或 `product`。範圍狀態沿用 `IN_PROGRESS`、`BLOCKED`、`PAUSED`、`SCOPE_COMPLETE`。另以專案核准紀錄記 Gate 決策。 |
| `blocker` | 遇阻時列出缺少的來源、衝突原文或必要裁決。允許先回報已知欄位。 |
| `packet_id`、`change_id`、`acceptance_command` | Gate 4 成包時填卡號與可執行命令。開工前填 `execution_authorization_ref` 指向卡號、可寫路徑與停止位置的明確授權，並連到開始寫程式前已存在的 OpenSpec change。 |
| `candidate_revision`、`evidence` | 該階段受驗版本。產品證據另記實際執行的程式提交、建置或映像雜湊，以及適用的設定、遷移與測試資料版本。每筆列 `kind`、`revision`、`ref`、`case` 與 `result`（`pass`、`fail`、`not_run`）。`ref` 指向含執行者、環境、時間、輸入與原始輸出的可重取紀錄。 |

`evidence.kind` 使用 `design`、`prototype`、`plan`、`mock`、`product`、`deployment` 或 `business_acceptance`。`case` 使用 `positive`、`negative` 或 `review`。Gate 3 以同版設計或原型佐證，具介面時，每筆原型證據以 `viewports` 列出實際操作的 `desktop`、`tablet`、`phone`，合計須涵蓋三者與正反例。一份報告可依案例分別引用其中的原始紀錄。Gate 4 以同版施工計劃佐證。產品完成須有同一候選版本、正例和反例均通過的 `product` 紀錄。需求基線與受驗版本能分別追溯。

```json
{
  "work_id": "WORK-17",
  "categories": ["UX-04", "BE-04", "BE-06"],
  "source_revision": "1111111111111111111111111111111111111111",
  "requirements": [{"id": "FR-17", "ref": "srs.md#approval"}],
  "source_approval_ref": "decisions.md#approved-srs",
  "effect": "business_write",
  "write_contract": {"operation_ref": "api.md#approve", "authorization_ref": "roles.md#manager", "persistence_ref": "transactions.md#approve-once"},
  "contract_refs": ["contracts/openapi.yaml#approve", "contracts/state_machines.yaml#pending"],
  "actor": "主管",
  "condition": "本人已登入且申請仍待核准",
  "action": "在待辦頁核准申請",
  "expected": "重新載入後仍為已核准，且只有一筆狀態轉移",
  "counterexample": "唯讀者送出同一操作時，伺服器拒絕且資料維持待核准",
  "owner": "開發者甲",
  "reviewer": "驗證者乙",
  "stage": "gate3",
  "scope_status": "IN_PROGRESS"
}
```

將工作紀錄匯出為 JSON 物件，每個檔案一項。以 Python 3.9 以上從本技能目錄執行 `python scripts/check_work_item.py work-17.json`。盤點整個專案時，以 `--requirements approved-ids.txt` 傳入從同一核准 RTM 匯出的一行一個需求編號，再傳入所有工作檔。提交階段審查時另加 `--complete-stage gate3`、`gate4` 或 `product`，檢查同批工作是否具備該階段結案證據。檢查器核對欄位、覆蓋關係與證據分類。驗證者須打開證據、重跑測試並與原文核對。對「核准申請」另測並行重送，獨立核對狀態轉移、稽核及契約定義的事件次數。

英文操作說明可採 ASD-STE100 Issue 9。程序句最多 20 個英文單字，說明句最多 25 個英文單字。中文依語意與可讀性檢視。文件檢查器的語法提示可用於文字審查，產品正確性以原文與行為驗證判定。[ASD 英文程序規則](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf#page=87) · [ASD 英文說明規則](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf#page=95)
