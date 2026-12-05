---
name: autodev
description: 依專案規格執行開發、審查、測試與交付。適用於已授權的功能或研發施工包。以 devteam 承接規劃或交接，透過 OpenSpec 追蹤實作，依原始需求獨立驗收。
---

# AutoDEV 開發與驗收

先確認使用者授權的交付範圍。全案交付依序經過規劃、OpenSpec 開發、資安審查、程式碼審查、測試、容器部署、瀏覽器操作、視覺驗證、修正與最終驗收。單卡、規劃或檢視任務在該次交付邊界結束。分別記錄已實作、已實測、已部署及已取得業務驗收的狀態。

## 1. 由 devteam 承接規劃

- 先讀 [v4.4 整合契約](../../references/ai-agent-development-standard-v4.4-integration.md)，依序載入不可變基線、兩份 Always-on Profile、專案保護政策及適用的 Profile。57 項強制需求保留原文條件。開工記錄任務編號、工程基線、直接與間接 Requirement IDs、生命週期、風險、可寫範圍及驗證計畫。
- 呼叫 [devteam](../devteam/SKILL.md) 時，明列「本次只交付規劃或施工包核對結果」及本次範圍。由 AutoDEV 接回同一任務的開發與驗收。若已有本版 devteam 產物，核對後沿用。
- **承接研發案**時，先讀程式庫根目錄的 `INTENT.md` 或等效交接入口，依[研發施工包交接規則](../../references/rd-handoff.md)核對核准版本、施工包、業務需求、契約與本次授權。步驟 1–6 已有的核准成果以原文銜接。若使用者只要求解讀或審查，交付理解、差異與建議即止。
- **新需求**由 devteam 按實際缺口完成規劃、角色分工、風險與驗收條件。沿用專案技術選型與鎖定版本。技術範例依專案語言選用。[規劃指南](../../references/planning-guide.md)

Gate 3 分析交回[系統分析技能](../system-analysis-doc-set/SKILL.md)的設計與原型；Gate 4 規劃交回[開發計劃技能](../intent-driven-dev-plan/SKILL.md)的施工包與命令。已授權的產品工作依[共用交接格式](../system-analysis-doc-set/references/agent-handoff.md)核對同版本的實際正反例。

## 2. 依 OpenSpec 進行開發

1. 每張授權的任務卡對應一個 change。先尋找穩定的卡號與既有 change，再依 [OpenSpec 整合方式](../../references/openspec-integration.md)選擇已安裝的技能、CLI 或檔案方式。保留 `new → continue/ff → apply → verify → archive` 生命週期。寫產品程式前須有 active change。
2. 在 `proposal.md` 或等效紀錄保留核准來源與工程契約，在 `specs/` 對應每個可觀察的業務條件，在 `tasks.md` 列出實作、測試與所需證據。需求衝突交由核准人處理，從上游契約更新後才調整實作。
3. 同一張研發卡的前端、後端與測試共用 change。依切片完成真實入口到結果的行為。前端沿用已核准設計與 `ui-ux-pro-max` 工作方式。後端可依任務使用分段迭代或已有的 Ralph Loop，兩者遵守同一範圍與停止條件。[開發作法範例](../../references/development-workflows.md)

## 3–9. 審查、測試與修正

| 階段 | 實際執行與留存的證據 |
| --- | --- |
| 3. 資安審查 | 依變更涉及的信任邊界檢查伺服器授權、租戶隔離、輸入驗證、敏感資料、稽核及錯誤處理。留存獨立審查與必要掃描結果。[資安檢查表](../../references/phase-checklists/phase-1-security.md) |
| 4. 程式碼審查 | 核對契約、相依方向、既有呼叫端、冪等與失敗恢復。使用該程式庫的建置、型別與程式風格檢查。[程式碼審查表](../../references/phase-checklists/phase-2-code-review.md) |
| 5. 測試 | 依 v4.4 與任務條件選取單元、整合、壓力、基準、併發、各知情程度與 E2E 測試。保留執行結果與覆蓋率。既有全流程覆蓋率基準為整體至少 80%、核心邏輯 100%，並遵守專案核准門檻。[測試範例](../../references/test-examples.md) |
| 6. 容器與部署 | 於本次授權環境檢查映像版本、遷移、健康、重啟恢復與回滾。標示環境實際執行的版本。發佈、外部部署與環境異動依專案授權。[部署指南](../../references/deployment-guide.md) |
| 7. 瀏覽器操作 | 有介面的任務以專案指定的瀏覽器走過實際角色流程，檢查資料及權限，記錄畫面與錯誤。自動化測試、真實瀏覽器及業務驗收各自記錄。 |
| 8. 視覺驗證 | 依核准設計檢查桌面、平板、手機的版面、可讀性、鍵盤焦點及狀態。保留對應版本的畫面證據。[視覺測試](../../references/visual-testing.md) |
| 9. 修正與複驗 | 依原始失敗條件重現與修正，重跑受影響的測試。效能數字依核准目標、工作負載與環境量測。全角色盲測依專案規定先完成整輪再集中修正。[調整檢查表](../../references/optimization-checklist.md) |

## 10. 獨立驗收與歸檔

驗證者從核准原文取出預期行為，依同一個 `candidate_revision` 重跑關鍵正例與能揭露錯誤實作的反例。把需求編號、測試或操作、實際結果與證據位置連回 change。使用 Mock 或缺少信箱、瀏覽器、上游服務等必要環境時，明列實際驗到的邊界及仍待驗的項目。

實作、測試、文件、Review、Scan、Conformance 與適用的部署證據須屬同一候選版本與 v4.4 基線。實作者不得自我核准。缺少必要證據、掃描錯誤或未裁決偏離，維持 `BLOCKED`。完成本卡的獨立驗證後才歸檔。業務簽認由專案指定核准人作成。[驗收檢查表](../../references/acceptance-checklist.md) · [驗收報告範本](../../references/acceptance-template.md)
