# Smoke Tests

## 2026-10-26｜任務中心初始化與一致性｜MC-001

- 如何測試：正式 Rust CLI 執行 `doctor --root .`、`status --root .`、`verify --root .`。
- 預期結果：任務表可解析、無不明任務狀態；工作集與摘要不過期；檔案驗證成功。
- 實際觀察：`doctor` 回報 `status=pass`、`tasks=pass`、`writer_lock_recovery=pass`，並註明目前沒有 Done 任務需要 completion passport；`status` 回報 `status=ok`、`stale=false`、`sourceFresh=true`、4 tasks；`verify` 回報 `status=pass`、SHA-256 digest `80abea64d7994d3aebafde4d7b8974d94057354ee468e9fb5588beb01ea30716`。
- 結果：Pass（僅限 MissionCenter 工作區檢查；不代表程式測試、CodeRabbit review 或發布通過）。
- 日期：2026-10-26
- 任務 ID：MC-001
- 執行類型：automated

## 2026-10-26｜README 依賴版本與 CLI 範例查證｜MC-004

- 如何測試：比對 README Python 最低版本與目前鎖定 NumPy package METADATA；執行 README 中 `inspect --panels` 範例並確認 CLI 回報，再以補上 `--roi` 的範例重跑。
- 預期結果：README 最低 Python 版本符合鎖定依賴；panels 範例帶齊必要 ROI 輸入並成功產生 PNG。
- 實際觀察：NumPy METADATA 標示 `Requires-Python >=3.12`；README 原 `3.10` 已修正為 `3.12`。`inspect --panels` 缺 `--roi` 修正前 exit 1，補上 `--roi` 後 exit 0 並產生 PNG。
- 結果：Pass（限 README 本地查證；不是 CodeRabbit finding，也不代表整體程式測試或發布通過）。
- 證據：`local-reports/coderabbit-20261026/documentation-check.json`、`readme-corrected.json`。
- 日期：2026-10-26
- 任務 ID：MC-004
- 執行類型：manual

## 2026-10-26｜第一輪 CodeRabbit 審查完整性與 disposition 紀錄｜MC-002

- 如何測試：核對公開安全的逐項 review 表，確認總數、修正／反證 disposition，並核對其中記錄的 targeted 驗證摘要。
- 預期結果：review 狀態為 completed；9 項 findings 均有明確處置；每項處置有簡要查證或驗證依據。
- 實際觀察：[Review 摘要](history/code-review-2026-10-26.md)記錄 150 個 reviewed files、9 issues（2 major、7 minor）、0 errors；8 項成立並修正，一項 issue 6 以路徑實值相同及兩種 equality 實測反證拒絕。針對性檢查結果亦列於同一摘要。
- 結果：Pass（僅驗證第一輪 review 完成與逐項處置紀錄；不是整合／smoke 測試、第二輪 review 或發布通過）。
- 日期：2026-10-26
- 任務 ID：MC-002
- 執行類型：manual
## 2026-10-26｜修正 finding 的 targeted regression 與 19-layer smoke｜MC-003

- 如何測試：root 執行受影響 Node／Python／image／vendor regression suites，以及 19-layer smoke workflow。
- 預期結果：受影響回歸檢查通過、預期輸出影像可生成；匯出目錄搬移後仍能由官方 Core 讀取，VTS runtime 引用有效。
- 實際觀察：最終 [Review 摘要](history/code-review-2026-10-26.md)記錄 Node 20/20、Python 10 passed/1 skipped（junction pass）、vendor 9 files/53 tests、六個 workspace build、19-layer smoke 產生 10 PNG；實際搬移匯出目錄後官方 Core 讀取 77 poses、14 frames、0 failures、最大誤差 0.49328 px 以內，VTS runtime references valid；final doctor ready=true。
- 結果：Pass（限摘要列明的最終本機 checks 與合成 fixture Core/VTS 引用驗證；未啟動 VTS，不代表發布已完成）。
- 日期：2026-10-26
- 任務 ID：MC-003
- 執行類型：automated

## 2026-10-26｜官方 taskDigest 與 MC-002 passport gate｜MC-002

- 如何測試：按安裝版 Mission Center v0.5.2 對應 GitHub release tag source 的 `canonical_task_digest` 實作與 task parser canonical alias，從 `tasks.md` 的 MC-002 canonical 欄位計算 digest；以安全 findings summary 建 passport，再執行正式 Rust `transition MC-002 Done`。
- 預期結果：Rust transition 驗證 passport digest、evidence refs 與 9 項 disposition，成功將 MC-002 從 Review 轉為 Done。
- 實際觀察：官方 Rust CLI transition 回報 `from=Review`、`to=Done`、`written=true`、`status=committed`；gate 接受依官方算法產生的 digest 及 evidence refs。初次計算被 gate 拒絕後，依官方 task parser 確認目前表頭 `Labels`／`Comments` 不映射到 canonical `Tags`／`Notes`，按實際 parse 結果重算後通過；未保留被拒絕的 passport 狀態。
- 結果：Pass（只完成第一輪 CodeRabbit review 與 9 項 dispositions 的 MC-002 gate；不代表 MC-003 實作驗收或發布通過）。
- 日期：2026-10-26
- 任務 ID：MC-002
- 執行類型：automated

## 2026-10-26｜MC-003 passport transition 與工作區最終驗證｜MC-003

- 如何測試：使用官方 v0.5.2 digest／parser 契約建立 passport，依序執行正式 Rust transition；完成後執行 `sync`、`doctor`、`status`、`verify`。
- 預期結果：MC-003 passport 通過並由 Review 轉為 Done；任務來源同步、completion passport 檢查與檔案驗證成功。
- 實際觀察：Rust transition `In Progress→Review` 與 `Review→Done` 均為 `committed`；最後 `doctor=status pass`、`tasks=pass`、`completion_passport=pass`；`status=ok`、`sourceFresh=true`、`stale=false`，MC-002／003 為 Done、MC-004 為 Review；`verify=status pass`。
- 結果：Pass（僅限 MissionCenter passport 與工作區一致性；MC-004／Epic 仍等實際發布證據）。
- 日期：2026-10-26
- 任務 ID：MC-003
- 執行類型：automated

## 2026-10-26｜README、授權展示圖片與 main 發布核對｜MC-004

- 如何測試：核對本機發布 commit、push 輸出、GitHub `refs/heads/main`、遠端 README 與 `assets/examples/` 三圖 metadata/blob SHA，並檢查最終本機 Git 狀態與分支。
- 預期結果：程式修正、README 與僅獲授權的三張展示圖片推送至 `main`；遠端內容與本機相符；工作樹乾淨且無額外分支。
- 實際觀察：commit `e6504fd8bf4d4457e8526543130bd5b56e1110f4`，push exit 0（`9b038c6..e6504fd main -> main`）；GitHub connector 獨立讀取遠端 main 同一 SHA，確認 README 新標題／三圖標籤與三個 PNG metadata；三圖 blob SHA 逐一與本機 Git 相同。執行後 Git status porcelain 為空、分支只有 `main`，且 `main` 與 `origin/main` 同步。root 記錄實際觀察時間為 2026-10-26T09:53:23Z（台北 17:53）。
- 結果：Pass（程式／README／限定展示圖已公開推送；這是第一次發布，不代表後續 MissionCenter receipt-only 更新已推送）。
- 證據：[發布 commit](https://github.com/Gale0418/VTuberTailor/commit/e6504fd8bf4d4457e8526543130bd5b56e1110f4)、README 與 `assets/examples/` 三圖。
- 日期：2026-10-26
- 任務 ID：MC-004
- 執行類型：manual

## 2026-10-26｜MC-004 與 MC-001 完成 passport transition｜MC-001

- 如何測試：依官方 v0.5.2 digest/parser 契約建立完成 passport，使用 Rust CLI 對 MC-004 執行 Review→Done，對 MC-001 執行 In Progress→Review→Done。
- 預期結果：passport 與發布證據通過；所有 Epic／Task 均為 Done，無未完成 blocker。
- 實際觀察：三個 Rust transition 均回報 `status=committed`、`written=true`；狀態最終為 MC-001～MC-004 全 Done。首次程式與 README／授權展示圖發布已由上方 MC-004 核對；最終 MissionCenter receipts 待 root 做 docs-only commit/push，這是發布後的收據同步。
- 結果：Pass（限 MissionCenter passport gate 與本輪既有發布證據；docs-only 收據同步尚未發生）。
- 日期：2026-10-26
- 任務 ID：MC-001
- 執行類型：automated


## 2026-10-28｜CDI3 合成回歸｜MC-008

- 如何測試：在 vendor/puppetloom 使用 macOS Node 24、獨立的相容原生依賴與短產物路徑，執行 `vitest run --config vitest.config.ts packages/core/test/cubism.test.ts`。
- 預期結果：CDI3 共用眨眼 ID 唯一，正反排列均保留左右名稱；同檔測試通過。
- 實際觀察：1 個測試檔、9 項測試全部通過。
- 結果：Pass（合成資料與該測試檔；尚非新角色匯出或 VTS 實機驗收）。
- 日期：2026-10-28
- 任務 ID：MC-008
- 執行類型：automated


## 2026-10-28｜r32 macOS 官方 Core 基線｜MC-006

- 如何測試：以本機 VTube Studio 的 `Live2DCubismCore.bundle` 及 `probe-core-render-contract.ps1` 讀取既有 r32 MOC，套用 5 個頭部／身體姿態，比對既有 Core 原始座標。
- 預期結果：載入 MOC，讀回對應姿態且座標與既有基線一致。
- 實際觀察：Core 5.0.0、23 參數、31 drawable、5 poses；37,330 個座標最大差異 0，缺項 0。
- 結果：Pass（離線 Core 幾何；不是 VTS 攝影機或圖集視覺驗收）。
- 日期：2026-10-28
- 任務 ID：MC-006
- 執行類型：automated


## 2026-10-28｜r32 VTS 頭部參數觀察｜MC-006

- 如何測試：使用者在既有 VTS 載入本機測試角色 r32，開啟「頭部左右」與「身體左右」設定；觀察面板數值變動，並由使用者以相同攝影機對照 Hiyori。
- 預期結果：確認 FaceAngleX 輸入及對應輸出是否有變動。
- 實際觀察：頭部輸入約 -6.66 至 -2.71、輸出約 -20.45 至 -9.45；身體輸入與輸出也變化。使用者確認 Hiyori 能跟隨轉頭，並指出 r32 轉頭與衣物動態不足。
- 結果：Pass（僅面板顯示的追蹤映射有變動；不代表實際視覺表現合格）。
- 日期：2026-10-28
- 任務 ID：MC-006
- 執行類型：manual

## 2026-10-28｜跨平台證據驗證與匯出器回歸｜MC-008

- 如何測試：使用 macOS Node 24 與任務專用相容原生依賴，執行 `packages/core/test/verify.test.ts`，以及 `cubism-native.test.ts` 的根目錄與雜湊篩選案例；另執行 `scripts/tailor.ps1 smoke`。
- 預期結果：相對路徑跨平台可讀，外連、越界、缺檔與錯誤雜湊受檢查；匯出器能定位來源並拒絕不符雜湊；合成專案流程正常。
- 實際觀察：證據路徑測試 8/8、匯出器定位測試 2/2 通過；合成 smoke 產生 19 個圖層及 10 張 PNG。完成後從另一個工作目錄執行 CLI 實際匯出本機測試候選成功。
- 結果：Pass（限上述合成測試、smoke 與 CLI 匯出；證據清單本身未由不可變歷史錨定）。
- 日期：2026-10-28
- 任務 ID：MC-008
- 執行類型：automated

## 2026-10-28｜候選模型官方 Core 與 atlas 檢查｜MC-009

- 如何測試：將獨立候選輸出為 MOC 與 atlas，以本機官方 Core 讀回並與來源取樣比較，產生姿勢畫面。
- 預期結果：模型可載入，姿勢數據在容許誤差內，貼圖畫面可供審查。
- 實際觀察：兩個候選各載入 23 個參數與 31 個 drawable，分別檢查 82 組姿勢，產生 16 張 atlas 畫面；位置最大誤差 0.384424 px，失敗 0。先前存在的低 alpha 邊緣雜點仍可見。
- 結果：Pass（離線 Core／atlas 數值檢查；視覺瑕疵與 VTS 實機驗收仍待處理）。
- 日期：2026-10-28
- 任務 ID：MC-009
- 執行類型：automated

## 2026-10-28｜頸領混合姿勢 Core／atlas 補充檢查｜MC-009

- 如何測試：對獨立候選 MOC 使用本機官方 Core 讀取中性、身體左右與頭身混合共 9 組姿勢，再以同一輸出 atlas 產生離線畫面。
- 預期結果：頸部與衣領隨身體參數變化，混合姿勢不出現可見透底裂縫。
- 實際觀察：每組讀取 31 個 drawable；身體左右 0.4 時，下頸頂點最大位移約 11.307／10.980 來源像素，上衣最大位移約 20.576 來源像素。所檢視的局部畫面未見明顯透明裂縫。
- 結果：Pass（限指定姿勢離線 Core 幾何與 atlas 畫面；VTS 即時動態仍待驗證）。
- 日期：2026-10-28
- 任務 ID：MC-009
- 執行類型：automated

## 2026-10-28｜多模型比較與頭身連動候選｜MC-009

- 如何測試：逐一檢查 VTS 內建及其他本機模型的設定、圖層與官方 Core 中性／角度端點；對獨立候選重新匯出、執行官方 Core 和 atlas 檢查，另核對身體左右及頭身混合姿態。
- 預期結果：候選的可見圖層能共同響應身體參數，中性外觀不變，混合姿態無明顯斷裂。
- 實際觀察：受檢參考模型 9 個；候選中性預覽 before/proposal 雜湊相同；Core 讀取 82 姿態、31 drawable、位置最大誤差 0.412325 來源像素，失敗 0。指定身體左右姿態中，舊版 10/31 drawable 位移、候選 31/31；離線混合姿態圖未見明顯接縫。
- 結果：Pass（模型與離線 Core／atlas；參考模型混色與 VTS 實機、物理時間序列仍需各自驗證）。
- 日期：2026-10-28
- 任務 ID：MC-009
- 執行類型：automated

## 2026-10-28｜綠底透明接縫 QA helper｜MC-009

- 如何測試：使用合成 RGBA fixture 執行 `tests/native-tools.test.mjs`，另以既有 16 張已驗證 atlas frames 產生三種底色 contact sheet，並執行 `smoke`。
- 預期結果：透明孔顯示指定背景、實色像素保持、來源 PNG 不變；原白底與深色底輸出一致，綠底能顯示透底。
- 實際觀察：9/9 tests 通過；原白底／深色底檔案 SHA-256 與抽出 helper 前一致，綠底新檔存在；smoke 通過，19 layers／10 PNG。82 poses 與數值 threshold 未變。
- 結果：Pass（通用 helper 與合成流程；不代表最終角色視覺或 VTS 驗收）。
- 日期：2026-10-28
- 任務 ID：MC-009
- 執行類型：automated

## 2026-10-28｜轉頭與眨眼交叉 QA、r48 分層驗收｜MC-007、MC-009、MC-010

- 如何測試：通用 QA 加入 yaw 兩端與雙閉眼／左右單閉眼交叉姿態，保留原 16 個視覺姿態；合成 fixture 驗證非標準範圍、mapping gating、三色背景與來源 PNG 不變。以同一 r48 執行來源驗證、官方 Core／atlas、VTS 固定輸入、錄製相機重播、無注入取樣及實機目視。
- 實際觀察：native-tools 11/11，synthetic smoke 19 layers／10 PNG；獨立唯讀程式複審未見 P0/P1。來源驗證 valid，Core 88 poses／22 renders／0 failures，最大位置誤差 0.459539 來源像素；29/29 VTS 受控姿態、8/8 重播通過。6 組實機畫面確認全身衣物位置連動與正面軀幹；無注入待機 36 筆有左右轉頭與完整雙眼閉合，FaceFound 均 false。
- 結果：上述控制、重播、離線及無臉待機檢查 Pass with limits；獨立 Core 目視 P0=0、P1=0、P2=1，仍有微小透點與髮邊雜色。正式 r48 相機另取 43 筆均 FaceFound=false，正向 live-camera 尚未驗收，不能由前版 46/46 有臉樣本替代；不宣稱整體完工。
- 還原：NDI 與相機設定已還原；OBS 音效按使用者核准保持關閉，測試熱鍵已移除且從未觸發，控制注入停止、取景還原。模型與詳細證據存於私人目錄，未納入公開 Git。
- 日期：2026-10-28
- 任務 ID：MC-007、MC-009、MC-010
- 執行類型：automated、manual visual

## 2026-10-30｜compact native mapping／r69 fresh readback 回歸｜MC-010

- 如何測試：執行 `tests/native-tools.test.mjs` 的 formal compact verifier；以 r69 舊的 9 姿態輸入重播官方 Core fresh readback，逐姿態核對 43 drawables；另保留 synthetic `smoke` 的 create／verify／render 結果。
- 實際觀察：formal verifier 21/21 通過；r69 9×43 readback 0 failures，最大位置差約 0.000179、UV 約 6.86e−8；synthetic smoke 產生 19 個圖層／10 張 PNG。
- 結果：Pass with limits。synthetic smoke 沒有覆蓋真正 Core verifier；Core／atlas 幾何回讀也不等於材質視覺通過。r69 的 VTS 載入、實機畫面與真人追蹤驗收仍未完成。
- 日期：2026-10-30
- 任務 ID：MC-010
- 執行類型：automated、official Core readback

## 2026-10-30｜網格索引寫入保護回歸｜MC-007

- 合成 mesh guard 測試 4/4，calibration overrides 測試 18/18，core typecheck／build 通過；逐 binding 檢查、歷史 restore 與現有 generated split 均有覆蓋。
- 首次 smoke 的 create 因 CLI 建置過期中止；重新 build CLI 後，合成 smoke 成功建立並驗證 19 層、渲染 10 張 PNG，報告為 `/private/tmp/vtt-meshguard-smoke-20261030-retry/smoke-report.json`。
- 結果僅限工具流程與合成資料。完整 model snapshot 中更動過的 keyform 未證明重映射正確；角色外觀、Core／atlas 和 VTS 真人追蹤均未由此驗收。
- 後續加上 binding 改名／metadata 和 JSON 鍵排序的防護後，使用短測試產物根重跑 mesh guard 4/4、generated split/clone focused 5/5、core typecheck 與重新建置 CLI 後 smoke 19 layers／10 PNG 通過；最新 smoke 報告 `/private/tmp/vtt-meshguard-rename-smoke-20261030/smoke-report.json`。保守比較可能誤拒合法常數變形，仍不構成 remap correctness proof。
- 為保留合法完整 model snapshot，後續已移除上述跨 keyform 拒絕策略；最新只阻擋未提供 snapshot 的危險寫入。最新 focused 測試 3 passed／1 skipped，typecheck、CLI build 及 synthetic smoke（19 layers／10 PNG）通過；報告 `/private/tmp/vtt-meshguard-compatible-smoke-20261030/smoke-report.json`。完整 snapshot 仍可能攜帶錯誤索引，沒有驗證 remap。

## 2026-12-29 · MC-013 · Cubism Skill 0.2.0

- 目標是讓新角色可以沿用製作方法，能找出回正、拉伸、串動與漏測。以合成資料驗工具，不動既有模型。
- 使用 Skill Creator 的 quick_validate.py 分別檢查倉庫及已安裝的目錄連結，兩處均通過。使用公開文件試走「30 個參數已滿，斜轉折耳、浮髮，衣服下墜，禁止開鏡頭」的案例，補上從材料點取樣和插值的方法。
- Windows 10、PowerShell 7、Node 24.24.0、Python 3.13.11。執行 setup 完成六個 workspace 建置，doctor 的必要項目通過。smoke 以合成角色取得 19 層、10 張 PNG。沒有配置選用的 Java 原生匯出器。
- scripts/test.ps1 執行 Python 17 通過、1 跳過（Windows 無檔案符號連結權限），Node 81 通過、11 跳過（未提供核准的 PurismCore Web runtime）。舊版 keyform-store 已納入。另在 WSL 執行封存測試 4/4、衣物測試 7/7，涵蓋 Windows 跳過的連結測試。
- 在引擎執行 Vitest 的 desktop-preview-state、calibration-mesh-guard、verify、renderer-texture-loading 四組共 23/23。Vite 回歸先以 Node 內建匯入重現失敗，切換 browser 入口後成功。校正證據的 Windows 長路徑失敗以縮短測試專用名稱修正，歷史還原測試保持原斷言。
- 依 garment-check.md 的合成範例實跑。上衣和裙襬各反應 2 px，峰值各延遲一格，串動與回正殘差皆為零。額外測等邊斜切與鏡射，原先只比較外框邊長會誤過。補對角線與繞序後，兩者皆拒絕，剛體旋轉與平移仍通過。
- 更新工具 self-test 8/8，doctor 通過。候選 ZIP 的 467 個檔案逐檔核對雜湊，檢查新指南的本機連結與路徑，新舊包裝用到的圖像及 PSD 均可對回原有 Git 物件。沒有新增角色檔、VTS 預設、影片或工作區目錄。
- 上述範圍限於 Skill、合成資料及指定引擎回歸。未重跑整套上游測試、真人追蹤、Cubism Editor 匯出或 VTS 播放。轉頭與衣物指南中的角色數字取自先前各版實測。

### CodeRabbit · MC-013

已取得本次程式碼外部審查同意。CLI 0.7.6 在無遠端的暫存倉庫以空基準比較 150 個檔案，合計 1,464,241 bytes。涵蓋 scripts、tests、lib 的 41 檔、Skill 與維護文件、此次有關的引擎改動及舊核心與測試。先排除角色、媒體、SDK、安裝依賴、鎖檔、快取、建置產物、無關上游文件和個人設定。這是範圍內全檔審查，沒有把倉庫所有檔案送出。

1. 第一輪回報 review_completed，清單 150/150，0 issues、0 errors。
2. 本機另以斜切與鏡射重現外框邊長檢查的盲點。修正後只複審 scripts/check_garment_motion.py、tests/test_garment_motion.py 與 references/garment-check.md，清單 3/3，0 issues、0 errors。兩輪共使用兩次額度，未送第三次。
3. 逐行核對完成事件、審查清單和最終 150 個檔案內容。Windows 預覽、建置、長路徑、測試遺漏與胸章盲點均由本機驗證發現。原始審查輸出留在公開紀錄之外。

## 2026-12-29 · MC-014 · 相依套件修補

- 觸發原因是推送時 GitHub 顯示 44 則既有 Dependabot 警示。這是推送時的數字，與 npm 依套件統計的項目不同。後續套件版本和型別匯入改動在兩輪 CodeRabbit 之後，另以本機測試驗收。
- 在引擎根目錄以 npm 11.6.2 讀取 package-lock.json。初始 npm audit 為 22 項（4 critical、10 high、8 moderate），只修相容版本的隔離副本為 13 項，另調整 ag-psd、sharp、Vite、Vitest 後為 8 項（0 critical、1 high、7 moderate）。命令 npm audit --omit=dev 為 0。含開發依賴的掃描仍會以非零狀態結束。
- 依據包含 [ag-psd 的 PSD 解碼修補](https://github.com/advisories/GHSA-6w3r-6hpr-hp6p) 與 [Vite 7 的受影響版本](https://github.com/advisories/GHSA-p4f5-76q4-ffq7)。只調整實際 npm 引擎，未改歷史封存。沒有採用 npm audit fix --force 建議的打包器降版。
- 剩餘高等級項目是 tar，中等級為 @electron/universal、app-builder-lib、dmg-builder、electron-builder、electron-builder-squirrel-windows、minimatch、semver。後續需在相容版本可用時重測 Windows 安裝包和 macOS 打包鏈。未製作桌面安裝程式。
- 使用新鎖檔安裝後，第一次 build 因 sharp 型別匯出方式改變而中斷。三處改為具名型別匯入。重建六個 workspace，doctor 必要項目通過。比較升級前後相同合成 PSD 的 19 層、專案指紋、10 張 PNG 檔案雜湊與解碼 RGBA，全部一致。
- Vitest 5.1.2 執行 18 檔共 144 項通過，涵蓋素材工作流、合成、離線渲染、網格、姿勢、桌面預覽與貼圖。包裝工具重跑 Python 17 通過與 1 跳過，Node 81 通過與 11 跳過。跳過原因同 MC-013。未重跑完整上游、Photoshop 或實機。
- 最終再以 setup 從新鎖檔重裝，核對安裝狀態記錄的 SHA-256 與鎖檔相符。doctor 必要項目通過，重新產生的專案指紋與 10 張 PNG 均和更新前一致。

## 2026-12-29 · MC-015、MC-016 · 桌面打包與 Pillow

基準 `2a19047`，修補 `ebd5e88`。[逐項複驗表](dependency-review-2026-12-29.md)保留套件關係、每則 GHSA、版本範圍和遠端狀態。測試使用合成 PSD，未開啟相機、Cubism、VTS 或私人角色。

| 驗證方法 | 預期與實測 |
| --- | --- |
| 在引擎目錄執行 `npm ci --no-audit --no-fund`、`npm run build`、`npm ls tar minimatch semver node-gyp electron` | 本機 Node 24.24.0、npm 11.6.2。鎖檔安裝、六個工作區建置及相依樹檢查通過。node-gyp 13.2.0 從空目錄安裝 Node 標頭，確認 node.h、win-x64 的 node.lib。 |
| `npm audit` 與 `npm audit --omit=dev` | 完整掃描由 1 高、7 中降為 0 項。略過開發依賴的掃描維持 0 項。 |
| 主程式與選用分層環境分別執行 `python -m pip check` | 兩者均無相依衝突，分層工具的 31 項測試全數通過。主環境 Python 3.13.11。 |
| `./scripts/test.ps1`、WSL 的 `python3 -B -m unittest discover -s tests -p test_archive_workspace.py`、引擎指定 Vitest 回歸 | Windows Python 18 項通過，1 項因建立符號連結權限跳過，WSL 封存測試 4/4 通過。Node 81 項通過，11 項選用 Web Core 測試跳過。引擎 18 檔 144/144 通過。 |
| `./scripts/tailor.ps1 doctor` 及 `./scripts/tailor.ps1 smoke` | 必要檢查通過。前後 19 層專案指紋相同，10/10 PNG 逐檔 SHA-256 相同。選用 Java 匯出器未配置。 |
| Skill 驗證及 `python scripts/skill_update.py package --repo-root . --out <隔離路徑>.zip` | 驗證成功，檢查 468 個檔案對應清單雜湊、指南連結、角色與素材邊界。未發布 Release。 |
| [Windows x64 建置與啟動](https://github.com/Gale0418/VTuberTailor/actions/runs/52434117475/job/162200745587) | GitHub 全新環境產生非空的 NSIS 安裝包。本機與 Runner 都以 `scripts/check_desktop_package.mjs` 直接啟動打包後的程式，驗證隔離 profile、Electron 42.11.18、編輯畫面與透明雜訊預設關閉。未執行系統安裝、解除安裝或正式簽章。 |
| [macOS arm64 建置與啟動](https://github.com/Gale0418/VTuberTailor/actions/runs/52434117475/job/162200746026) | 在 macOS 15 Runner 以全新環境安裝、建置並封裝 ZIP，用 ditto 解壓後實際啟動其中的應用程式。與 Windows 相同的隔離設定及編輯畫面檢查通過。未做公證或正式簽章。 |

另在引擎目錄執行 npm run typecheck，六個工作區皆通過。本機也完整建立 Windows x64 安裝包，使用 generate-update-manifest.mjs 產生更新清單後獨立重算，大小 159,600,581 位元組，SHA-256 為 141f96395294955169bb1a3d6c6f1da4992c93c4ced5306856f9ff1a4ccf4080，皆與清單相符。安裝包和更新清單只供本機測試。

補測 @electron/universal 的單一架構檔名規則。該工具只支援 macOS，直接呼叫內部函式時 Windows 路徑分隔符會使查找失敗。WSL 以兩個合成 ASAR 測到同一程序立即回讀可能早於串流寫入完成。分開寫入、合併、回讀程序後，minimatch 11.0.30 的符合及拒絕案例均通過，合併檔內容一致。此項只測合成資料，沒有建立雙架構 Mach-O。

### CodeRabbit 複核

本輪一次審查 10 個小檔，排除產生的鎖檔與大型資產。4 項均標為 Major。逐項查過，沒有重現所擔心的版本或設定衝突。暫存審查目錄已清理。

| 核對項目 | 反證 |
| --- | --- |
| python · `requirements.txt` | Pillow 13 需要 Python 3.11 以上。主環境文件已要求 3.12 以上，符合鎖定版 NumPy。OTA 工作使用 3.11 且不安裝影像環境。選用分層指令檢查 3.11 以上。 |
| profile · `scripts/check_desktop_package.mjs` | `apps/desktop/electron/main.ts` 在初始化時優先取用 PUPPETLOOM_E2E_USER_DATA，沒有開發模式限制。實機檢查 app.isPackaged 與 app.getPath('userData') 都符合預期。 |
| electron · `build/windows/electron-builder.yml` | 依賴宣告、鎖檔、實際安裝與打包程式的版本皆為 42.11.18。 |
| lock · `vendor/puppetloom/package.json` | 送審範圍外的鎖檔有同步更新。本機及 Windows Runner 均以 npm ci 全新安裝，npm ls 確認覆寫只落在指定的版本範圍。 |

## 2026-12-30 · MC-017 · Cubism Editor 指南與獨立工具

[程式與指南 6072487](https://github.com/Gale0418/VTuberTailor/commit/6072487d1be53c8a73e857bdb2f8c1819014d9c2) · [變形器操作](../references/cubism-deformers.md) · [安裝與舊版使用說明](../references/getting-started.md) · [自動驗證](https://github.com/Gale0418/VTuberTailor/actions/runs/52588420095)

- 界線。原先 524 個追蹤檔案，含 401 個 vendor 檔案。保留 Git 歷史，核對舊版封存與還原來源。現版不追蹤 vendor，沒有改動本機角色、Editor 工程、VTS 或舊版匯出器。歷史紀錄仍可由固定版本連結查閱。
- 入門測試。用 Git 索引建立沒有 vendor、node_modules 或既有虛擬環境的副本。以 PowerShell 7 執行 setup、doctor、smoke 及 compare。指定不可用的 Node 路徑，影像功能仍通過。Python 3.13.11、NumPy 2.5.4、Pillow 13.0.0，pip check 通過。相同圖片可見 RGB 最大差和透明度平均差均為 0，已知單像素差異的最大值為 24，測試也能抓到刻意模擬的漏檢。
- 回歸。Windows 初次跑乾淨副本時，Python 程序在影像測試途中結束，沒有例外訊息。另行啟用診斷分開跑，再用 test.ps1 複驗。最終 Python 21 項通過、1 項因 Windows 檔案符號連結權限跳過。Node 32 項全數通過，包括合成網格與 VTS 測試。沒有把模擬檔當成有效模型試播。
- 更新器。執行 quick_validate、skill_update.py self-test、doctor 及 package。自測 8 項通過，ZIP 共 43 個清單檔案，逐檔核對 SHA-256、指南連結及兩張原畫參考圖。沒有發布 Release。
- 文件依據。核對製作紀錄、官方父子層設定、角度 XY 和四角覆寫說明。沒有在本輪重新綁定、重開 Cubism 工程或進行 Core、VTS 和真人追蹤驗收。

### 跨平台驗證

[Ubuntu](https://github.com/Gale0418/VTuberTailor/actions/runs/52588420095/job/162723267143) 和 [Windows](https://github.com/Gale0418/VTuberTailor/actions/runs/52588420095/job/162723267786) 的全新 checkout 都通過 22 項 Python、32 項 Node、8 項更新器自測及 43 檔封裝。兩邊皆實際執行了本機因權限跳過的連結測試。[macOS 工作紀錄](https://github.com/Gale0418/VTuberTailor/actions/runs/52588420095/job/162723267545)也確認 22 項 Python、32 項 Node、8 項更新器自測及 43 檔封裝全部通過。

### 複核與處置

CodeRabbit 在獨立副本審查 26 個變更小檔，未傳送角色、二進位檔、整份舊引擎或產生的鎖檔。三項均為 Major。另做兩項實際呼叫測試。暫存審查副本已清理。

| 項目 | 如何複驗與處理 |
| --- | --- |
| CR-doctor | 模擬診斷退出碼 19，後續測試回傳 0。原 CI 會誤報成功，加入逐步退出碼檢查後正確保留 19。 |
| CR-pwsh | 移除搜尋路徑中的 pwsh，原先直接執行 Node 測試失敗。現在僅在獨立 Node 測試找不到執行檔時跳過三項 PowerShell 整合測試。正式測試入口指定可執行檔，仍需通過。 |
| CR-grid | 乾淨副本與 ZIP 都有 lib/web-grid-reproject.mjs。測試已實際匯入兩個具名輸出並驗證運算，不需改動。 |
| local-junction | 由安裝連結執行時原先回傳成功卻沒輸出。修正 Node 入口判斷，從實際安裝路徑打包，讀回中文名稱和模型引用。 |
| local-collision | 原來額外的待機動作可能覆寫原模型引用的同名檔案。加入排他複製，合成測試驗證原檔內容不變，失敗後也不留下半成品。 |
