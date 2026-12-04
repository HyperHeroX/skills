# devteam 迴圈與停止條件

一般模式依 [devteam 技能](../skills/devteam/SKILL.md) 保存狀態與續作。只在獲准持續執行整個流程時使用可選的 Stop hook。每次切換步驟前核對本次授權、當前施工包、工程基線與斷路器。

## 可選的 Stop hook

Claude Code 與 Codex 使用本外掛的 [hooks.json](../hooks/hooks.json) 啟動 [Node.js hook](../scripts/devteam-stop-hook.mjs)。它只處理工作目錄下已啟用的 `.claude/devtem-loop.local.md`。有指定 session 時依相符 session 處理。保留原有迭代上限、completion promise 與對話紀錄相容方式。

當使用者暫停、施工受阻或已完成這次授權時，依[命令格式](commands.md)回報 `PAUSED`、`BLOCKED` 或 `SCOPE_COMPLETE`。hook 結束目前的重試迴圈。`docs/.devteam/` 的續作與稽核紀錄仍可讀取。完整專案仍使用原 completion promise。

## 恢復

1. 讀取 `docs/.devteam/status.json`、`circuit_breaker.json` 與對應 change。研發案依[施工包交接規則](rd-handoff.md)核對原始版本。
2. 若阻塞原因已解決且原授權仍有效，可依使用者指示恢復。斷路器狀態或失敗次數只用於診斷。缺少契約、實作授權或驗收證據仍需個別處理。
3. 以實際輸出、獨立驗收結果及作用範圍更新紀錄，避免將進度訊號或重試次數視為成功。
