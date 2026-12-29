<!-- Generated materialized view. Do not edit directly; rebuild from canonical MissionCenter files. -->
<!-- mission-center-derived schema=1.0 fingerprint-format=sha256-v2-lf source-fingerprint=8046cf7841c4b3d5367ec879447216ec57766698308f74c2024b9fd5d3280127 -->
# 任務簡報

- 最後整理: 2026-12-29
- 來源指紋: `8046cf7841c4b3d5367ec879447216ec57766698308f74c2024b9fd5d3280127`
- 唯一真實來源: `tasks.md`
- 專案: MissionCenter
- 北極星: MissionCenter workspace
- 週期: Unassigned

## 今日摘要 · 2026-12-29
- MC-013 · 把三分之四側臉、逐幀找浮髮與胸章量測整理成可重用的 Cubism Skill。README 保留用途與入口。修正瀏覽器建置、Windows 預覽與測試範圍，回歸結果見 smoke-tests.md。
- 同日 · CodeRabbit 審查 150 檔及複審 3 檔均無問題。角色與 VTS 設定未納入公開變更。早期真人追蹤任務維持原狀。
- MC-014 · 推送回報既有相依警示，另對實際 npm 鎖檔測試。影像、測試及相容間接依賴更新後，正式依賴 0 項，開發打包鏈仍有 8 項。合成圖逐像素和檔案雜湊一致。範圍、未測項目見 smoke-tests.md。
- MC-015 · 2026-12-29，`ebd5e88` 修補桌面打包鏈與 Pillow。完整 npm audit 已歸零。六個工作區重建後，合成專案指紋和全部 10 張 PNG 與更新前一致。本機 Windows 以及 GitHub 的 Windows 和 macOS Runner 都已驗證封裝與隔離啟動。
- MC-016 · 逐一核對 44 則 Dependabot 警示，43 則已修復。#44 尚無修補版，保留追蹤並加上影像流程回歸測試。

## 重要護欄 (0)
- 無

## 需要時再讀
- 目前工作（6 項）→ `working-set.md`
- 修改任務生命週期／順序 → `tasks.md`
- 查閱理由／證據 → `decisions.md`、`notes.md`、`smoke-tests.md`
- 簡報／工作集過期或截斷 → 執行 `mission_maintenance.py sync` 後再讀 canonical files
