<!-- DEVTEAM-RULES-START v1.1 -->

## devteam 開工與續作

- 使用 devteam 時先執行工程標準 v4.4 preflight。依目前使用者授權、受保護的專案政策與已核准契約決定範圍。狀態檔或待辦清單用於定位進度。
- 承接研發案先讀 `INTENT.md` 或等效交接入口、獲准版本的施工包及其引用的需求原文和契約，記下正例、反例與寫入界線。全新需求依一般規劃流程處理。
- 一張獲准施工的卡對應一個 OpenSpec change。分工、測試與證據放在同一 change。先查既有進度，再依 `new → continue/ff → apply → verify → archive` 處理，產品程式寫入前須有 active change。
- 續作先核對 `docs/.devteam/status.json`、當前授權與 change。研發卡另核對 `project_handoff` 的來源、版本、卡號、change。核准來源衝突、必要證據不足或寫入越界時，保留阻塞原因，交回裁決。
- 驗證者依原始需求重跑正反例，保存同一候選版本的結果。實作、獨立驗證、部署及業務簽認各自標示。只在本次授權的任務之間接續。規劃完成、最後一張授權卡完成或使用者要求暫停時，保存進度並交回。
- 詳細欄位與恢復方式請從安裝的 `devteam` 技能開啟「研發施工包交接規則」。規則同步依專案保護範圍執行。

<!-- DEVTEAM-RULES-END -->
