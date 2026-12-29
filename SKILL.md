---
name: vtuber-tailor
description: "用 Live2D Cubism Editor 製作或修正 2D VTuber 角色。適用於原畫拆件、三分之四側臉、頸根漂移、浮髮、折耳、眨眼與母音、全身和衣物物理、逐幀疊圖與 VTube Studio 交付。可接手現有 CMO3、分層 PSD 或立繪。"
metadata:
  version: 0.3.0
---

# VTuberTailor

先確認正在編輯的 CMO3、參考原畫和播放器實際載入的模型版本。保留原始檔和舊版同機位畫面。將修改另存為可重開的 Cubism 工程。從影片取姿勢和遮擋時機，造型、比例與配色以使用者核定的原畫為準。

## 依症狀選擇工作

1. 只有立繪或 PSD 時先看[拆件與補畫](references/source-art-and-parts.md)。從最大轉角反推遮擋範圍，保留原像素。確認補畫範圍與授權，程式化改圖需有本次使用者的明確同意。勿把舊角色的素材、座標或授權套到別人身上。
2. 已有 CMO3 時直接在 Live2D Cubism Editor 檢查參數、變形器、網格與遮罩。先看[變形器實作](references/cubism-deformers.md)，確認換父層前後同姿勢不漂移。依[大角度轉頭](references/large-angle-turns.md)試做最難的一側，分開處理頸根、臉緣、五官和髮束。先看轉出、急停、換向、回正，再擴到另一側及俯仰組合。
3. 表情、身體與配件看[全身綁定](references/cubism-rigging.md)。關掉物理先驗靜態鍵，再加入慣性。衣襬串動、胸章拉長或腰線裂開時，按[衣物量測](references/garment-check.md)和相同姿勢的靜態基準比較。
4. 用[固定鏡位疊圖](references/production-and-qa.md)核對正面、兩側極值和中間幀。在 Editor 另存、重開並匯出，再依 [VTS 交付](references/migration-and-vts.md)用獨立設定試播。未獲授權勿開鏡頭、收音或覆蓋正式套件。
5. 分別記錄原畫差異、工程重開、匯出成品、Core 與圖集畫面、VTS 實測和未驗項目。若程序未能連接 Editor 或播放器，明說實際完成的範圍。合成測試不能代替目視驗收。

## 有需要才安裝工具

先讀[安裝與指令](references/getting-started.md)。在倉庫根目錄執行 `./scripts/tailor.ps1 help` 查看選項。影像檢查用 `inspect`、`compare` 和 `smoke`，衣物座標用 `garment`，Editor 匯出後才用 `package-vts`。這些指令不會編輯 CMO3 或產生 MOC3。

## 選用更新

每次工作階段首次使用本 Skill，若允許 Python 和網路，執行一次 `python <實際技能根目錄>/scripts/skill_update.py check --automatic`。只在有新版時通知一次。更新、回復及更新器診斷見[維護說明](SKILL-MAINTENANCE.md)。更新器只暫存已驗證的套件，不自動替換工作目錄、連結、角色工程或 VTS 設定。
