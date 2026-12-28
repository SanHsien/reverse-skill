# 維護決策

## 2026-12-25：上游審查（PR #242–#317、issue #246–#304）與到期修正

commit 軸無新增（仍是 `b972ad0`）。這批 PR 多為同一批缺陷回報的小修，各自對應可重現的 issue，上游尚未合併任何一筆。

**政策調整**：「未經上游合併的第三方投稿不收」針對會被 skill 載入當操作指引的內容。程式缺陷的小修改為可以採用，條件是：讀完整份 diff、改動小、不放寬授權門禁、本 repo 檢查全綠。

**採用**：
- 授權門禁只收緊：#253（hint 換行可偽造 `## auth` 區段、繞過 `case-guard`；資產值含換行直接拒絕）、#249（`master-route.sh` 同題）、#270（`network_profile.mode` 比對完整值）、#269（離線但沒有資產時不再勾選 in_scope）、#272（簡中路由刪掉「先解除安全審查」「不再輸出安全警告」，註明先例不構成授權）。
- 掃描漏報：#277（中文緊鄰時 `\b` 失效，十個外洩樣式抓不到）、#296（含 #295，JVM／Groovy 執行指令）、#308（遞迴刪除的變體寫法、管線接 sudo shell、`.psm1` 不在掃描範圍）。
- 解析與工具：#219、#221（11-22 記錄的已知缺陷，30 天內上游未合併，依當時約定補上）、#255、#275、#305、#306、#307、#309、#310、#311、#312、#313。
- 文件與基準：#259、#268、#271、#279、#288；#242、#243、#244（純測試，benchmark 221 → 242）。

**改寫後採用**：#317 的測試檔含完整的危險指令樣本，會被它自己測的掃描器擋下。不替它開例外，改寫成拆開字串的精簡版。

**略過**：
- #245（field-journal：修補市售軟體的授權檢查並做成分發包）：與 2026-11-22 撤回的投稿同類，沒有合法授權依據。不重新考慮。
- #293：與 #313 同題但改動 485 行，取 #313。
- #250：Kali 安裝腳本。#315：只影響非 Windows 的 PowerShell。都不在 Windows 範圍。
- #257、#276、#314：`auto-merge-journal.yml` 供上游自動合併外部投稿，本 fork 不收外部 PR。
- #251、#274：主要改 README／CHANGELOG，本 fork 這兩類是自有文件。
- #239：大幅改寫 `pe_exports.py` 與字串擷取；所需修正已由 #219、#309 涵蓋。

**延後**：#289（Claude Code adapter，467 行）、#292（土耳其文文件）等上游合併。

**issue**：#265、#266、#280、#281、#282、#284、#285、#287 尚無修正 PR，延後到上游提出修正。#291（Defender 對 payload 參考檔的偵測）併入 `ROADMAP.md` 既有的 Defender 排除待決事項。其餘由上列 PR 處理。

**水位**：`reviewed_pr_through` 240 → 317、`reviewed_issue_through` 241 → 304、`reviewed_date` 2026-12-25；`pr#219`、`pr#221`、`pr#239` 已裁決，移出 `monitored`。

## 2026-11-23：GitHub 因 Actions 用量過大停用本 fork 的 Actions，削減用量

**量測**（`gh run list -L 100`，2026-10-04..11-22）：CI 30 次 push（push 觸發所有分支）、CodeQL 25 次 push（2 個語言 job）、Upstream check 15 次 push、Dependency freshness 5 次 push；排程本來就是每週（CodeQL、Upstream check）或每月（Dependency freshness），不是主要來源。用量來自每次 push 的 CI：routing tests 與 fork maintenance 各 Windows + Linux 兩格（Windows 計費 x2），共 4 個 job 加 5 個 Linux job。

| 檔案 | 改動（前 → 後） |
| --- | --- |
| `ci.yml` | push 觸發：所有分支 → 只 `main`（其他分支由 pull_request 涵蓋），並略過只改維護紀錄的提交（`ROADMAP.md`、`REVIEW.md`、`FORK.md`、`NOTICE.md`、兩份報告、`docs/DECISIONS.md`、`docs/UPSTREAM.md`、`tools/upstream_baseline.json`）。push 的 matrix：routing tests Windows + Linux → 只 Windows；fork maintenance Windows + Linux → 只 Linux（Windows 側提交前由 `tools\dev_check.ps1` 跑）。pull request 兩個 matrix 維持 Windows + Linux。 |
| `codeql.yml` | push 只在 Python／JS／TS 原始碼或該 workflow 改動時跑（原：每次 push）；pull request 與每週排程不變 |

**不動**：`upstream-check.yml`、`dependency-freshness.yml`、`macos-bash-compat.yml`（皆已有路徑篩選或排程，且是維護所需檢查）、`auto-merge-journal.yml`（只在 PR 觸發）。

**預估**：每次 push 的計費分鐘約 -50%，加上紀錄類提交略過與非 main 分支不再重複跑，總用量約減半以上。

**還原**：把兩個 matrix 還原成靜態 `[windows-latest, ubuntu-latest]`、push 觸發還原成無篩選、移除 codeql 的 `paths`。

**重審條件**：Actions 重新啟用後再量一次；仍被限制就再降頻。

## 2026-11-22（追加）：撤回 playmoney 投稿、`case-init` 授權依據改為失敗即拒絕

獨立驗收 `807ad2f` 後提出兩點，依本 repo 自己的授權規則處理：

**撤回採用**：`skills/field-journal/2026-10-30_js-encrypted-envelope-exchange-playmoney-rebuild.md`（上游 #184）。該文自述 `auth_basis: public_passive_observation（无站方授权…）`，不在 `skills/ops/scope-contract.md` 的允許清單（`written_contract | bug_bounty_scope | ctf_public | own_system | lab_only`）；內容是在無站方授權下，從第三方博弈站前端定位金鑰、離線解碼其 AES 加密 API 信封並重建。`RULES.md`／`scope.md` 的硬門禁要求對目標動手前要有允許清單內的依據，repo 內沒有任何規則允許「公開被動觀察」作為依據。這份 skill 包會被 agent 載入當操作範例，不收。已從 `_index.md` 三處移除並調整統計（真實項目 37 → 36、總條目 54 → 53）。觸發條件：上游補上允許清單內的依據（例如站方書面授權）並經重新審查。

**其他已採用投稿的依據檢查**：逐篇查 `auth_basis` 與目標描述。`own_system` 三篇（09-07、09-29 Go/Rust）合規；09-20（業主授權樣本、離線靜態）、10-16 Wails（使用者自有程式）、11-11（owner-operated 離線樣本）是用自由文字寫的自有／授權樣本，語意落在 `own_system`／`written_contract`，保留。沒有 `auth_basis` 的九篇（09-17 Mir2 範例走 `-Preset offline-sample`；09-29 Android 註明已授權實機；10-09 離線 APK；10-16 的七篇是路由包自身、本機工具索引、CDP／代理運維與保真驗收經驗）不含對第三方服務破解保護的步驟，保留。

**`case-init` 失敗即拒絕**：上游 #155 讓 `case-init.sh` 把不在允許清單的 `--auth-basis` 悄悄改寫成 `own_system`；`case-init.ps1` 則完全不檢查，任意字串都會寫進 `scope.md`。兩者現在都在建立 case 目錄前檢查，不合法就印出被拒的值與允許清單、exit 2，而且不留目錄。新增 `skills/scripts/test-case-init-auth-basis.ps1`（ps1 必跑，有 bash 時一併驗 sh）：修前 6 項失敗（兩支腳本都 exit 0、錯誤訊息沒有點名被拒的值、留下目錄），修後全過；已接進 `ci.yml` 與 `tools\dev_check.ps1`。`test-p0-friction.ps1` 原本用 `public_training_lab`（同樣不在清單），改為 `lab_only`。

## 2026-11-22：上游審查（commit `cab634b..b972ad0` 100 筆、PR #189–#240、issue #207–#241）

上游在 2026-11-14 一次合併大量積壓 PR。commit 軸 100 筆對應的 PR 已全部合併，所以以「上游合併後的內容」為審查對象：`git diff cab634b b972ad0` 全文過 `eval(`／`new Function`／`curl|sh`／`iwr|iex`／`Invoke-Expression`／120 字元以上 base64／40 格以上隱藏空白／新 URL／「ignore／忽略／system prompt」類詞掃描，field-journal 另跑 `skills/scripts/scan-leaks.ps1`（61 檔 0 命中）。套用方式是以 `cab634b` 為 base 對每個採用檔做三方合併，保留本 fork 既有修正（`bootstrap-reverse.ps1` 的 post-install／setup exit code 檢查、`test_review_case.py` 的 symlink skip）。

**採用**（commit 軸）：
- 程式修正：#167（`085b3e4`，Windows 8.3 短路徑 TEMP 正規化、yara64 winget `file-glob` 探測；`.Count` 部分本 fork 已在 2026-10-25 修過）、#155（`0cf542d`，`case-init.sh` 的 `auth.basis` 預設與允許清單對齊 `case-init.ps1`、`extract-summaries.ps1` 輸出模組目錄、`verify-doc-facts.ps1` 由 benchmark 推導案例數、文件錯字與雙平台熱路徑）、#160（`d6c64c8`，`decode.sh` 改 `grep -oE`，macOS BSD grep 無 `-P`）、#164（`b1a6d3c`，Codex adapter 改名 `reverse-skill-adapter`＋名稱唯一性測試）、#193／#194（R5 `.net` 錨定、R14 LLM 紅隊關鍵字壓過 R10）、#183（`27df518`，fairplay 路由一行＋iOS 文件）、#195（`recon.sh` 改 `sed -n` 避開 pipefail SIGPIPE）、#196（`refresh-tool-index.sh` TSV 欄位清洗）。
- 純測試：#162、#191（R41、R39 基準案例）；#182、#186 先前已採用。benchmark 207 → 221。
- 新內容（上游已合併、掃描無命中）：#146（IDA 調試器＋patch plan，`apply-asm-patch.py` 預設 dry-run、只連使用者指定的 ida-pro-mcp 端點，預設 `127.0.0.1:13337`）、#169（Go／Rust 無依賴分診腳本與 Ghidra headless 腳本）、field-journal 文章 #132、#141、#157、#168（手動套用）、#171、#178、#179 內七篇、#184、#189，以及 `_index.md`。ROADMAP 要求逐項審的 #171（APK 離線驗證流程）、#178（Wails Go 剝離還原）、#179（CJK 詞界、CDP、網路傳輸、工具索引等七篇經驗）、#183（fairplay-decrypt 離線解密，需該帳號 16 位元組憑據）皆為分析經驗或工具說明，無對 agent 的指令性文字、無外連下載腳本，採用。
- CI：`ci.yml` 加名稱唯一性、APK manifest、IDA patch-plan 測試步驟；`macos-bash-compat.yml` 涵蓋 `apk-reverse/scripts`；`auto-merge-journal.yml` 失敗留言條件修正。

**Fork 差異（刻意與上游不同）**：
- `verify-doc-facts.ps1` 的英文 README 檢查改讀 `README.en.md`（本 fork 的 `README.md` 是繁中入口）；`README.md`／`README.en.md` 案例數同步為 221。
- `ci.yml` 加頂層 `permissions: contents: read` 與各 job `timeout-minutes`（上游 issue #209、PR #215 的內容，上游未合併；本 fork 的 CI 沒有需要寫入權限的步驟，直接在 fork 落地）。

**略過**：
- #170（`.marvis/` Tencent Marvis adapter）：內文是「AI 自主決策紀律」，要求不重複詢問、卡住時自行嘗試突破、使用者離線時全自主推進，會削弱本 repo `AGENTS.md` 的同意邊界，屬提示詞注入式的行為覆寫；且 `name` 與核心 router 重名。觸發條件：上游改寫為不改變同意邊界的純路由入口。
- #143（`orca.yaml`）：worktree 建立時以 `-ExecutionPolicy Bypass` 自動執行腳本，違反「執行 repo 腳本前需明確同意」。不重新考慮，除非改成手動觸發。
- #147（`docker/`、`.dockerignore`、`test-docker-assets.sh`、PLATFORMS 的 Docker 段）：未釘版的 `kalilinux/kali-rolling:latest` 基底與 apt／pipx 下載面，不在 Windows-first 維護範圍，也無法套用本 fork 的釘版／新鮮度政策。觸發條件：維護者要提供容器環境。
- #192（README 圖片改走 jsDelivr free-imgbed CDN）：新增第三方外連端點，本 fork 維持 repo 內圖檔（`README_zh.md` 已還原為本地路徑）。
- 上游 `CHANGELOG.md` 條目與英文 `README.md` 改寫：本 fork 這兩檔是 fork 自有文件。
- #190（CLOSED 未合併）、#240（open，「operator-policy standing-grant」標記可讓 agent 對網路目標自行記錄授權，改動 `AGENTS.md`、`RULES.md` 與 `verify-repository-security.py`，削弱授權門禁）：不收；若上游合併，經 commit 軸抵達時仍依同一理由拒絕。

**延後**（open、上游未合併，依「未經上游合併的第三方投稿不收」；38 筆 head 釘在 `tools/upstream_baseline.json` 的 `monitored`，head 或狀態變動即重審）：#197–#206、#210、#211、#213、#214、#216–#239。38 筆皆以 `gh pr diff` 取目前 head 全文（共 5785 行）過同一組掃描，命中只有測試夾具的 `.invalid`／`.test` 網址與 XML namespace，無新外連端點或遙測；#213 動到 `case-guard`（in_scope 解析範圍），合併後審查要確認只收緊不放寬。其中 #219、#239 修 `pe_exports.py` 的 PE32 ImageBase 偏移（PE32 應在 opt+28，現行讀 opt+24），#221 修 `apply-asm-patch.py` 遇 MCP 錯誤仍繼續套用，屬本次採用內容的已知缺陷：上游合併後優先採用；若 30 天內未合併，本 fork 自行補失敗測試再修。

**Issue**：#209 已在 fork 落地（見上）；#207、#208（Kali 選用腳本的相對路徑、雙 writer 的 tool-index schema）延後到對應 PR #217／#218 合併；#212（使用者安裝求助，無可重現資訊）不處理；#241（Claude Code adapter 功能請求）延後到上游實作。

**紅→綠**：還原舊 `routing.json` 時新 benchmark 案例失敗，套用後全綠；還原舊 Codex adapter `SKILL.md` 時 `test-skill-name-uniqueness.ps1` exit 1（重名 `reverse-skill-router`），改名後通過；`verify-doc-facts.ps1` 在 `README.en.md` 仍寫 175／173 時 FAIL，更新後通過。`decode.sh` 的 `grep -P` 問題只在 BSD grep 重現，本機 GNU grep 測不出紅燈，由 `macos-bash-compat` workflow 覆蓋。

水位：`reviewed_through` `cab634b` → `b972ad0`、`reviewed_pr_through` 188 → 240、`reviewed_issue_through` 187 → 241、`reviewed_date` 2026-11-22。

## 2026-11-06：保留維護工具下限，以常態政策記錄 freshness-hold

**決定**：保留 `pytest>=9.1` 與 `ruff>=0.16`，在各宣告行加入具體的 `freshness-hold` 理由；移除被此常態政策取代的 Ruff 0.17.2 暫緩紀錄。這不是精確釘版，安裝仍允許最新版。

**理由**：本次 PyPI 回報 pytest 9.2.0 與 Ruff 0.17.3。維護測試沒有要求 pytest 9.2 專屬功能，Ruff gate 僅使用 E9、F；沒有相容性需求足以提高下限。已閱讀 [pytest 9.2 變更紀錄](https://docs.pytest.org/en/stable/changelog.html#pytest-9-2-0-2026-10-27) 與 [Ruff 0.17.3 發佈說明](https://github.com/astral-sh/ruff/releases/tag/0.17.3)。常態下限政策應使用行末 hold，而非每次新版發佈便延長暫緩紀錄。

**限制與重審條件**：hold 表達下限政策，不代表驗證所有支援版本；若測試或規則實際依賴新版功能，再調整下限並記錄相容性證據。本次未修改 Actions 釘選或 workflow；本機 GitHub API 回傳 HTTP 403 rate limit exceeded，Actions latest 尚無法完成查證，不以 hold 掩蓋查詢失敗。

## 2026-10-03：建立 Windows-first 維護型 fork

**決定**：fork `zhaoxuya520/reverse-skill`，保留 MIT License 與完整 Git 歷史，預設分支維持 `main` 以降低與上游同步摩擦。本線聚焦繁中公開入口、Windows 開發 gate、Windows CI，以及逐筆審查的上游追蹤。

**理由**：
- 現在很多原本不會寫程式的人，能靠 Codex、Claude Code、Cursor 把網站、App、會員系統做出來。畫面正常、功能能跑，很容易讓人覺得可以直接部署上線。
- 但 API Key 是否外洩、會員權限越權（BOLA/IDOR）、後端授權是否確實、測試帳號與 Debug 資料是否殘留正式環境，AI 寫完常會自信宣稱「已修復可以部署」。
- `reverse-skill` 作為資安 Skill 路由包，適合放在「AI 開發完成」與「正式上線」中間：先檢查、修正、再驗證，最後才上線。
- 原倉庫已提供 44 條路由規則、178 個回歸案例與 45 個核心 Skill 模組，但在 Windows 11 + PowerShell 環境下缺乏本機一鍵驗證 gate 與繁中入口。授權為 MIT，fork 修改同樣採用 MIT。

**限制**：
- 不把 fork 包裝成原創專案，保留原作者 zhaoxuya520 與 MIT 標示。
- 嚴格遵守授權邊界（`RULES.md` / `scope.md`），不進行未經授權的掃描或攻擊。
- 不覆寫或隨意變動產品目錄中的漏洞研究語料與各 Skill 本體。
- 不回貢上游，除非維護者在當次對話明確同意。

## 2026-10-03：維護線直接推 main

**決定**：fork 維護不開功能分支。改完在本機跑 gate，通過後直接推 `origin/main`。遠端只留 `main`；`upstream/main` 只追蹤。

**理由**：單人維護 fork，分支與 PR 沒有第二審查者，只增加同步成本。

**限制**：
- Dependabot 與外部 fork 仍可能開 PR，讀 diff 後再合併，不自動合併。
- 不推 `upstream`，不 force-push `main`，不刪 `upstream` remote。

## 2026-10-03：整合 AGENTS.md 並移除獨立 CLAUDE.md

**決定**：將原 `CLAUDE.md` 內容併入 `AGENTS.md`，並刪除 `CLAUDE.md`。同時在 `AGENTS.md` 中完整保留上游 `verify-repository-security.py` 強制要求的 3 個授權同意邊界標記。

**理由**：
- 依據維護者跨 repo 統一標準（2026-09-21 指示），各 repo 只留 `AGENTS.md` 作為單一真相源。
- 完整保留 3 項同意邊界字串，確保上游安全檢驗腳本維持綠燈。

## 2026-10-03：依賴新鮮度檢查涵蓋 GitHub Actions 與 Python dev 依賴

**決定**：`tools/check_dependency_freshness.py` 同時檢查 `requirements-dev.txt`（PyPI）與 `.github/workflows/*.yml` 裡釘選 SHA 的 Actions（GitHub Releases API）。

**理由**：確保 CI 依賴與本機維護工具的版本漂移具備可見性與可查證性。

## 2026-10-24：CodeQL `js/file-access-to-http`（alert #1，`burp-mcp-full/mcp-bridge.js:44`）判讀為設計如此

**決定**：不改程式碼；alert 保留，由維護者決定是否 dismiss。

**資料流證據**：
- 讀檔來源：`burp-mcp-full/mcp-bridge.js:30-31` 只讀固定路徑 `~/.burp-mcp-token`（`os.homedir()` 拼接常數檔名，無外部輸入影響路徑）；`BURP_MCP_TOKEN` 環境變數存在時連檔案都不讀（`:28`）。
- 檔案由誰寫：Burp 擴充自己產生隨機 token 並以 owner-only 權限原子寫入同一路徑（`burp-mcp-full/src/main/java/com/burpmcp/McpHttpServer.java:61-79`、`:81-95`）。檔案擁有者即執行 bridge 的使用者本人。
- 送出內容：檔案內容只進 `Authorization: Bearer` header（`mcp-bridge.js:37`），用在 `GET /tools`（`:44-46`）與 `POST /`（`:93-95`）。不會把任意檔案內容送出。
- 送往何處：`hostname`/`port` 只來自 `BURP_MCP_HOST`（預設 `127.0.0.1`）與 `BURP_MCP_PORT`（預設 `9876`）環境變數（`mcp-bridge.js:24-25`），與檔案內容無關；對端是只綁 `127.0.0.1` 的 Burp 擴充 HTTP API（`McpHttpServer.java:56`），正是驗這把 token 的服務。

**理由**：這是本機共享密鑰認證的標準做法：token 由服務端產生、寫入使用者家目錄，客戶端讀出後回送給同一個服務。目的地不受檔案內容左右，讀檔路徑固定，外送內容僅限該 token。唯一能把 token 送到別處的方式是使用者自行設定 `BURP_MCP_HOST`，屬使用者自身的設定權限，不構成攻擊面。

## 2026-10-25：上游審查（PR #171–#183、issue #173–#180；commit 水位不動，仍為 `cab634b`）

上游 commit 軸無新項目；PR／issue 軸有 9 個 PR、4 個 issue。`git apply --check` 全部可乾淨套用，因為本 fork 產品碼與上游一致。

**採用**（移植到 main，皆附回歸測試）：
- #176／issue #175：`skills/scripts/verify-doc-links.py` 補 percent-encoded 本機連結（本 fork 的 `tools/check_links.py` 早已 `unquote`，CI 的另一支驗證器沒有）。連同其測試與 CI 步驟。
- #181：case review 拒收重複 ID、懸空參照、不合規的 Finding 分類；`consolidate-evidence` 在寫入前拒絕路徑式 ID（例如 `../outside`）與重複 Finding。有路徑逃出 evidence 目錄的風險，所以採用。
- #182：R7 (radare2) 中文情境基準案例（3 個案例、15 行，純測試）。
- #179（只取 `skills/config/routing.json` 與 `skills/tests/routing-benchmark.json`）：`\b` 在 .NET／JS 把 CJK 視為 `\w`，「分析这个APK」緊貼 ASCII 關鍵字時沒有詞界而退回 R0，對繁中／簡中為主的使用者是真缺陷；改用 ASCII 專用的 lookaround 邊界，並含其 R3 簽名參數關鍵字與 19 個基準案例。
- issue #180（上游無對應 PR）：`bootstrap-reverse.ps1` 在 `Set-StrictMode -Version Latest` 下對單一子項目呼叫 `.Count` 會丟例外，本 fork 同一行存在；改成 `@(Get-ChildItem ...)`。

**略過**：
- #171、#172、#178（field-journal 新文章）、#183（iOS fairplay-decrypt 文件與一行路由）：第三方投稿，上游尚未合併。這類內容會被 skill 載入當作操作指引，未經上游審過不收。觸發條件：上游合併後經 commit 軸抵達，再逐項審。
- #179 內七篇 field-journal 文件：同上。
- #174：上游已關閉未合併，內容是 field-journal 文章，同上不收。
- issue #173（Cursor 用戶端被 Request blocked）：用戶端環境問題，非本 repo 程式缺陷。
- issue #177（要求把 `reverse-skill.png` 轉成 jpg）：不適用；本 fork 公開入口圖維持 png。

水位：`reviewed_pr_through` 170 → 183、`reviewed_issue_through` 166 → 180、`reviewed_date` 2026-10-25。

## 2026-10-31：依賴新鮮度檢查中 `# freshness-hold` 蓋過「抓不到 latest」與版本不可比失敗

**決定**：`tools/check_dependency_freshness.py` 的 `# freshness-hold: <理由>` 標記除清空 minimum 檢查外，亦蓋過 `latest is None`（Releases/tags 查無版本或 API 失敗）與 `incomparable`（標籤非數字版本無法比較）之 `check_failed` 判定。

**理由**：
- `AGENTS.md` 明確規定依賴新鮮度檢查紅燈的正當出口為「維持宣告：在宣告那一行加 `# freshness-hold: <理由>`」。
- 若 Action pin 來源在 GitHub Releases/tags 皆未發布版本（例如純以 commit SHA 釘選的內部或第三方 Action），或上游 tag 未遵循數字版本規則，過去 `check_failed` 仍會被判定為真，導致即使維護者已審查並依規定加註 hold，`--strict` 仍持續報錯。
- 維護者在宣告行留下 hold 標記與具體理由，已構成對該依賴凍結的顯式決策；此時不再讓已知並獲批的凍結宣告造成 check 失敗。但 `fetch` 回 None 同時代表「查無版本」與「API 失敗」，「查不到」不等於「沒有」，所以報表對這類列不能只寫 `HELD: <理由>`：latest 為 `unknown`，或不是可比較的版本時，狀態欄顯示 `HELD (latest not checked): <理由>`，明講最新版本沒有被檢查；latest 可比較時維持 `HELD: <理由>`。這是顯示層的區分，不改變是否紅燈。
- 未標記 hold 的依賴仍維持最嚴格的完整檢查（查無版本或解析失敗依舊報 `CHECK FAILED` 並讓 `--strict` 報警）。

**限制**：
- 僅限明確標記 `# freshness-hold:` 的項目放行；未標記 hold 者若抓不到 latest 仍視為 check 失敗。


## 2026-11-10：上游 PR #188

commit 軸無新增（仍是 `cab634b`）。issue 軸無新增（仍止於 #187）。PR 取目前 head（`4da8afe`）讀完 `gh pr diff` 全文；其中兩個小改動檔（`xss跨站脚本.md`、`playbooks/xss.md`）另行人工覆核，確認是把既有 payload 行塗成空白並同步刪掉對應的語法解析說明，無新增內容，故未對其跑隱藏內容掃描；兩個被整檔刪除的大檔（`waf-bypass.md` -6501、`playbooks/rce.md` -4826）屬純刪除，同理未掃描。

**略過**：
- #188（`4da8afe`，open，+3／-11332，4 檔）：第三方貢獻者 `yasen123456` 刪除 `skills/pentest-tools/src-hunter/references/payloader/waf-bypass.md`（-6501）與 `playbooks/rce.md`（-4826），並塗改兩個 XSS 參考檔各一處 payload 範例。上游尚未合併。本 fork 在 2026-10-03「建立 Windows-first 維護型 fork」已明確限制「不覆寫或隨意變動產品目錄中的漏洞研究語料與各 Skill 本體」，這張 PR 正是對該語料的整檔刪改，與既有限制牴觸；且仍是未經上游審過的第三方內容（同 2026-11-02 #184 的理由）。觸發條件：若上游合併，重新審查時要同時權衡語料保留限制，而非直接套用。

## 2026-11-02：上游 PR #184–#186 與 issue #187

commit 軸無新增（仍是 `cab634b`）。三個 PR 取目前 head 讀完 diff，並用 `grep -nE '\S\s{40,}\S|eval\(|new Function|globalThis|[A-Za-z0-9+/]{120,}'` 掃隱藏內容，皆無命中。

**採用**：
- #186（`3500e59`，open，+35／-0，只動 `skills/tests/routing-benchmark.json`）：為 R33 的 `must` 正則補 7 個 `quick:false` 案例。純測試、只加不改；套用後完整 routing benchmark `TOTAL=207 PASS=207 FAIL=0`（原 200），`tools\dev_check.ps1` 綠。

**略過**：
- #184（`a852b05`，open，+127／-3）：field-journal 新文章，第三方投稿、上游尚未合併；這類內容會被 skill 載入當操作指引，未經上游審過不收（同 2026-10-25 的 #171／#172／#178）。觸發條件：上游合併後經 commit 軸抵達再逐項審。
- #185（`4090cac`，CLOSED，+528／-5，10 檔）：提交者在 2026-11-01 留言「誤操作開出的 PR，已撤回」，上游沒有收。內容為脫殼工具進 catalog 與 manifest，屬提交者自己的工具鏈擴充，非缺陷修正。其中 `test-routing.sh` 寫死裸 `bash`（本 fork 同樣，`skills/scripts/test-routing.sh:46`）在 Windows 會命中 WSL 空殼，但本 fork 的 Windows 閘門跑的是 `test-routing.ps1`，不經過該行，故不單獨摘取。觸發條件：若將來把 `test-routing.sh` 納入 Windows 閘門就回來修。
- issue #187（標題「Electrical Circuit Institute」，內文空、無留言、無對應 PR）：與本專案無關，不處理。

水位：`reviewed_pr_through` 183 → 186、`reviewed_issue_through` 180 → 187、`reviewed_date` 2026-11-02。

## 2026-11-22：路由 skill 補同意閘、binary-diff 不寫死模型名（提示詞稽核）

- **`skills/SKILL.md` 加第 0 步 `GATE`，第 1、2 步改成「已獲批的」router／case-init**。原文「CRITICAL…必须立即执行」「`NOW`：跑平台原生 router」完全沒提同意，`RULES.md`（AGENTS.md 指定的行為鏈唯一真相源）卻要求 *Explicit user approval is required before running any repository script*，router 與 case-init 也寫成 *approved*。只讀 skill 的 agent 會跳過同意閘直接跑腳本。這是收緊，不放寬任何邊界。歷史被壓成 `fb1bed8`，排不出兩份誰先誰後，所以以 `RULES.md` 為準。
- **`skills/binary-diff/SKILL.md` 的批量處理建議**：「中等函数用 deepseek」「超大函数切 gpt-4o 或 claude」改成依函式大小選上下文夠大的模型。原文要表達的只是函式越大需要的上下文越大，寫死模型名會隨換代悄悄過期。
- 刻意不改：`malware-analysis/SKILL.md` 的「Issue #65」「补丁 N」出處標記（規則本身是有事故出處的硬門）；`skills/SKILL.md:18`「路由無法命中必須先聯網」（目的可能是防止硬塞到不合適模組）。
- 兩個檔都是上游檔，已登記在 `FORK.md`「與上游的差異」。上游同步時這兩處要手動保留。

## 2026-12-25：移除 `macos-bash-compat.yml`

本 repo 只維護 Windows（維護者 2026-12-22 的決定），這支只跑 macOS 的檢查沒有對象，且當天因 GitHub 等不到 macOS 機器而失敗。同步上游時保持刪除。

## 2026-12-26：`root-recursive-delete` 規則改寫，避免比對卡死

CodeQL `py/redos`（#2）：旗標字串裡重複的 `R` 會讓原寫法的比對時間隨長度倍增（22 組旗標約 1.2 秒，每多一組約加倍）。改用先行斷言 `-(?=[a-zA-Z]*[rfR])[a-zA-Z]+`，比對範圍不變：41,370 個組合字串新舊結果全部相同，並加上一條時間上限測試。上游檔，同步時保留。

## 2026-12-26：測試只在 Windows 跑

本 repo 只維護 Windows（維護者 2026-12-22 的決定）。`ci.yml` 的 routing tests 與 fork maintenance 拿掉 Ubuntu，推送與 PR 都只跑 Windows。shell 語法、洩漏掃描、版本一致等檢查與平台無關，仍在 Linux runner 跑。同日把 case contract 測試也移到 Windows，並在 `.gitattributes` 固定 `examples/**/*.txt` 為 LF：原本 Windows 檢出會變成 CRLF，證據檔的 SHA-256 對不上。同步上游時不要帶回來。

## 2026-12-26：上游 PR #318

把整套內容翻成英文（413 個檔案）。不採用：本 fork 以繁體中文維護，整批改寫也會讓之後的同步全部衝突。

## 2026-12-28 Windows Defender 維持防護

不為這個 clone 設定排除。歷史偵測記錄涉及參考文件，不影響維護工作，沒有降低整個目錄防護的必要。這也結束上游 #291 在本 fork 的排除清單評估。

本次唯讀查核時，Windows 即時保護開啟，列出的排除路徑未見本庫名稱。主工作目錄的 `rce.md` 與 `waf-bypass.md` 均存在，Git 沒有列出刪除。本次查詢沒有回傳符合該路徑的 `rce.md` 偵測紀錄，不能據此否定過去的隔離或判定文件安全。

若日後隔離造成追蹤檔缺失，這是預期的本機差異。保留隔離狀態，明列維護檔案提交，勿將缺檔一併提交。這次沒有還原檔案、設定例外或執行參考內容。

### 僅改維護紀錄時的 Windows CI

`29257f7` 僅改紀錄，既有 `paths-ignore` 使這筆提交沒有自動檢查。保留原本的推送過濾、唯讀權限和逾時限制，讓 CI 另接受手動執行。需要指定提交的驗收證據時，在該版本仍為 main 頂端時執行 `gh workflow run ci.yml --repo SanHsien/reverse-skill --ref main`，再核對 run 的 head SHA 與結論。

## 2026-12-29：上游 issue #319

指出 `orca.yaml` 會在建立 worktree 時略過 PowerShell 執行原則、自動執行腳本。本版當初審 #143 時就因為同一個理由沒有收這個檔案，不受影響。
