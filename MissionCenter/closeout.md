# Closeout

- Schema: 1.0
- Cycle: cubism-skill-02-deps
- Closed at: 2026-12-29T10:02:20+08:00
- Fingerprint format: mission-center-closeout-v2
- Source fingerprint: 4f00a82a2f891e6db7b75b77e995ebe6708c08947a3083a8f4e182454fd2dc29
- Tasks: 15
- 摘要: VTuberTailor 0.2.0 整理 Cubism 轉頭、全身與衣物指南，新增座標回歸檢查，另修復影像與測試依賴。
- 已完成: MC-013 完成工具及製作指南，兩輪 CodeRabbit 審查 150 與 3 檔，各 0 issues。MC-014 在審查後另更新套件與型別匯入，npm audit --omit=dev 回報 0。
- 未完成: MC-015 仍有 8 項開發打包工具警示。未驗證安裝包、選用的 PurismCore Web、原生匯出或真人追蹤。
- 風險: 不能用合成結果代替新角色的原畫與現場動態對照。npm 項目與 GitHub 警示計數不可互換。
- 冒煙測試: 詳見 MissionCenter/smoke-tests.md。建置六個 workspace，合成 19 層與 10 張 PNG 完全一致。指定引擎測試 144/144，Python 17 通過 1 跳過，Node 81 通過 11 跳過，WSL 補驗連結。
- 回顧: 轉頭須看中間幀。胸章須查對角線與翻面。套件修補先做隔離試算，按相同素材重建比對。
