# devteam 命令與狀態

啟動與續作依 [devteam](../skills/devteam/SKILL.md) 決定本次授權範圍。研發案先依[交接規則](rd-handoff.md)核對來源與卡號。

| 指令 | 行為 |
| --- | --- |
| `/devteam <任務>` | 開始規劃、單卡或獲授權的全案開發。 |
| `/devteam-continue` | 核對同一任務、版本、授權與阻塞原因後續作。 |
| `status`、`debug` | 分別回報進度或診斷，遮罩敏感資料。 |
| `pause` | 保存進度並暫停。 |
| `show circuit breaker`、`reset circuit breaker` | 分別檢查或依指示重設斷路器。需求與授權衝突仍須解決。 |
| `skip to step N` | 核對既有核准產物及必要證據，再定位該階段。 |
| `/devteam-reset` | 依重設命令處理工作狀態，保留已提交程式碼與專案文件。 |

## 狀態輸出

保存 `scope_status`。有進展時用 `IN_PROGRESS`。受阻、暫停、本次單卡或規劃已交付時，分別用 `BLOCKED`、`PAUSED`、`SCOPE_COMPLETE`。若有啟用 Stop hook，把狀態區塊放在回覆最末端，以純文字輸出，第一個欄位為 `STATUS`。其他欄位逐行使用大寫鍵名。下例表示只完成此次授權。

```text
---devteam_STATUS---
STATUS: SCOPE_COMPLETE
EXIT_SIGNAL: false
---END_devteam_STATUS---
```

全案沿用[訊號分析](response_analyzer.json)及[雙條件完成判斷](StateTemplate/exit_signals.json)。至少兩項完成指標與明確結束訊號齊備後，核對下列欄位再輸出既有格式。

```text
---devteam_STATUS---
STATUS: COMPLETE
STEPS_COMPLETED: 11/11
TASKS_REMAINING: 0
TESTS_PASSING: 100%
REQUIREMENT_BASELINE_DIGEST: 77478e2a918e6dc7984f79534abcd5415cdbb07bb2c7de2346aceb03e5484f4f
REQUIREMENT_CONFORMANCE: PASS
EXIT_SIGNAL: true
---END_devteam_STATUS---
<promise>devteam_COMPLETE</promise>
```

須先查核全案的直接及間接 Requirement IDs、來源條件、獨立 Review、Scan、Conformance 與同版實測及部署證據。一次授權完成的多張卡仍可在該授權內依序處理。
