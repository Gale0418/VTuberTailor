# 專案：VTuberTailor

## Cycle

`cubism-standalone-017`（MC-017）

## Goal

公開 Live2D Cubism Editor 大角度轉頭與全身製作方法，保留可獨立執行的影像、衣物、網格和 VTS 檢查工具。角色原件、建模輔助程式與個人設定留在本機。

0.3.0 以前的桌面引擎和自動匯出紀錄屬於[舊版](https://github.com/Gale0418/VTuberTailor/tree/f547e6ca2ceaa326f308bdb7832b280b977a8796)。舊任務保留原驗收狀態。現版操作以 [Skill](../SKILL.md) 和[安裝指南](../references/getting-started.md)為準。Pillow 上游修補仍由 MC-016 追蹤。

## Labels

`execution`, `verification`, `closeout`

## Activity log

- 2026-12-30 · MC-017。公開工作流程改以 Cubism Editor 的父子變形器、XY 關鍵形與回正疊圖為主。見[實作指南](../references/cubism-deformers.md)和[驗收紀錄](smoke-tests.md)。

- 2026-12-29 · `ebd5e88` 已推送 main。npm 完整掃描由 8 項降到 0。GitHub 已將 43 則標記為修復，剩餘 #44 另列 MC-016。

- 2026-12-29 · MC-013。將原生 Cubism 工程與引擎兩條流程分開。舊預覽及真人追蹤的待辦保留歷史狀態。新工具驗的是成對座標，沒有把合成測試算成模型或直播機驗收。

- 2026-10-26｜建立本輪任務中心紀錄；Rust `init` 回傳 `argument_error`，改以 Markdown 建立並由 Rust CLI 驗證／同步，未使用 Python fallback。
- 2026-10-26T09:06:57Z（台北 17:06）｜CodeRabbit review-1 開始｜150 unique files、1,319,318 bytes；來源 9b038c6，逐檔 SHA 一致，排除 binary/private/lockfiles 與無關大型文件。
- 2026-10-26T09:12:22Z｜CodeRabbit review-1 完成｜exit 0、`review_completed`、150 reviewed files、9 issues（2 major、7 minor）、0 errors；8 項修正、1 項以反證拒絕。逐項摘要：[Review 摘要](history/code-review-2026-10-26.md)。
- 2026-10-26｜README 本地查證並修正 Python 最低版本與 `inspect --panels` 必要 `--roi`；不是 CodeRabbit findings。
- 2026-10-26｜使用者授權 README 僅公開展示透明原圖、大頭照、完成品三張圖；不含完整模型、VTS 設定或其他私人素材。文案需呈現補繪／綁定／驗收流程，不宣稱完全無人工一鍵完成。
- 2026-10-26｜MC-003 最終驗證：Node 20/20、Python 10 pass/1 skip（junction pass）、vendor 9 files/53 tests、六個 workspace build、19-layer smoke 10 PNG；匯出資料夾搬移後官方 Core 77 poses／14 frames／0 failures／最大誤差 0.49328 px 以內，VTS runtime references valid；final doctor ready=true。Review-2 兩項 minor 均有 fail-first／pass-after 測試；critic_lite advisory 無 P0/P1。
- 2026-10-26｜MC-002 官方 digest source 已找到：公開 GitHub tag v0.5.2 `canonical_task_digest` 與 parser alias。正式 Rust passport gate 已接受 MC-002 並 committed Review→Done；算法及證據見 decisions.md、smoke-tests.md。
- 2026-10-26｜MC-004 已備妥 README／任務中心，狀態 Review，等待實際 commit、push 與遠端 main 證據。root 正準備首個發布 commit；發布前不把 Epic 標 Done。
- 2026-10-26T09:53:23Z（台北 17:53）｜首次公開發布完成｜commit `e6504fd8bf4d4457e8526543130bd5b56e1110f4` 推送 `main`，push exit 0；GitHub ref `main` 獨立核實同 SHA，README 與三張已授權 PNG 的 metadata／blob SHA 與本機相符；工作樹乾淨、只有 `main` 分支且與 `origin/main` 同步。發布詳情見 `smoke-tests.md`。後續只更新最終 receipt／closeout 任務紀錄，屬收據同步，不是程式或圖片首次發布。
- 2026-10-26T10:07Z｜MC-004 由 Review→Done；MC-001 依序 In Progress→Review→Done，正式 Rust passport gates 均 committed。MC-001～MC-004 全為 Done；程式、README 與三圖已在遠端。待 root 僅推送此後的 MissionCenter 收尾收據，並記錄第二次 docs-only commit，不宣稱其尚未完成。

## 先前發布紀錄 · 2026-10-26

- MC-002、MC-003 均已完成正式 passport gate 與 Review→Done transition。
- 當時的 MC-001～004 已結案，程式、README 與授權三圖已發布至 main。其後任務的狀態見 tasks.md。
