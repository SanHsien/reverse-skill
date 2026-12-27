# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。
> 現況段的數字是 2026-10-29 依 `main` `30a3ed450320` 查的快照，開工前先重查 GitHub。

## 現況

這是 zhaoxuya520/reverse-skill（逆向／授權滲透測試 skill 路由包）的 Windows-first 維護 fork。維護面健康：`main` 上 CI、CodeQL、Dependency freshness、Upstream check 最近一次皆 success，open PR 0 筆、Dependabot 與 Code scanning 告警 0 筆；issue 功能已停用，issue 數「未查到」不是 0（2026-10-29 `gh` 查詢）。2026-11-22 審完上游至 `b972ad0`（PR 至 #240、issue 至 #241），38 個上游未合併的 open PR 釘在 `tools/upstream_baseline.json` 的 `monitored`。卡住的只有一個安全設定決定：本機 Windows Defender 會隔離部分 playbook 檔（見近期第一列）。

## 近期：可以直接動手

| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |

## 中期：等條件成立再做

| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 審上游新 commit／PR／issue 並推進水位 | `Upstream check` workflow 轉 failure，或上游 `main` 出現 `b972ad0` 之後的 commit，或 `monitored` 釘住的 PR head／狀態變動 | 結論記入 `docs/DECISIONS.md`；`tools/upstream_baseline.json` 三個水位推進；`python tools/check_upstream_updates.py --strict` exit 0；`tools\dev_check.ps1` 綠 | Claude Sonnet | `tools/upstream_baseline.json`；`docs/DECISIONS.md:55-71` |
| 修 `master-route.ps1` 只帶 `mustAll` 不帶 `must` 的規則永遠不命中 | 有人要在 `skills/config/routing.json` 新增只用 `mustAll` 的路由規則 | 新增含該規則的測試（修前不命中，修後命中）；routing 回歸全綠 | Codex | 深掃報告「觀察但目前無害」（`skills/scripts/master-route.ps1:39-51`） |

## 刻意不做

| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 為 clone 新增 Windows Defender 排除 | 保持即時保護。若文件再次遭隔離，缺檔視為本機預期狀態，不還原、不提交該筆刪除。見 [裁決](docs/DECISIONS.md) | 有新的必要用途與維護者明確授權時重新評估 |
| 擴充 payload／playbook 內容或新增繞過手法 | 本 fork 是維護線，不是內容生產線；資安內容只核對雜湊與路徑一致 | 維護者明確要求並限定授權測試範圍 |
| 收未經上游合併的第三方投稿 | 內容會被 skill 載入當操作指引（`docs/DECISIONS.md:67`） | 上游合併後依中期第二列審 |
| 把公開入口圖 `reverse-skill.png` 轉 jpg（上游 issue #177） | 不適用，本 fork 維持 png（`docs/DECISIONS.md:71`） | 圖檔體積造成載入或 clone 問題 |
| 替 `main` 設分支保護或改寫歷史 | 維護者既定：直接推 `main`；多數 fork 已壓成單一 commit，與上游無共同祖先是已知事實 | 出現第二位寫入者 |

## 維護方式

fork：以 `Upstream check` workflow 為訊號（failure＝上游有未審項目），審完在 `docs/DECISIONS.md` 記採用與否並推進水位。直接推 `main`；Dependabot 只開 PR，CI 綠且讀完 diff 才合併。`CI` workflow 只在 push／pull_request 觸發，沒有手動觸發。
