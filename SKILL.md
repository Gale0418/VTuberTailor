---
name: vtuber-tailor
description: "在 VTuberTailor 中從 2D 角色原圖或分層素材製作、檢查與修復可動角色，處理 Live2D Cubism Editor 拆件、三分之四側臉、蛇頸、浮髮、折耳、五母音口形、衣物物理、尾巴、source asset／nativeCore／atlas 驗證、品質檢查與 VTube Studio（VTS）交付。當任務涉及 2D VTuber 角色素材、骨架／圖層、原圖保真、QA 或 VTS 套件時使用；一般插畫編修或無角色素材的圖像生成不適用。"
metadata:
  version: 0.2.0
---

# VTuberTailor

以原始角色素材為視覺權威，優先沿用使用者的可編輯工程及工具，產出可追溯、可搬移且能由證據支持的 2D VTuber 角色。先盤點使用者指定的範圍與素材，再依需要讀取下列參考，不要把單一角色的尺寸、座標、版本或絕對路徑寫成通用假設。

## 選擇工作路徑

1. 先辨識素材與當前版本。確認原畫、參考動作、現用工程和播放器載入的檔案。保留原件。先做最難的角度與回正，保留同鏡位舊版供比較。
2. 已有 CMO3 或指定 Cubism Editor，直接在 Editor 另存副本，保留分件和現有參數。讀[大角度轉頭](references/large-angle-turns.md)處理五官、折耳和浮髮，讀[全身綁定](references/cubism-rigging.md)處理口形、重心、尾巴和衣物。遇到動態拉伸或串動，依[逐幀量測](references/garment-check.md)取同姿勢基準和實際座標。只做這些操作可略過引擎安裝。
3. 單圖或 PSD 先讀[拆件](references/source-art-and-parts.md)。需要本倉庫工具時才依[安裝指南](references/getting-started.md)準備。引擎資料和 Editor 原生工程分開管理，確認過再轉換。
4. 交付前重開工程、匯出並核對實際載入版本。比較中立原畫、極值、中途換向及回正。分別報告差異、運動與測試範圍。依[交付流程](references/migration-and-vts.md)隔離試播，沒有使用者同意不得啟用鏡頭或覆蓋正式套件。

## 工具入口

- 從倉庫根目錄執行 `./scripts/tailor.ps1`。先用 `./scripts/tailor.ps1 engine capabilities --json` 確認引擎能力與版本；其他子命令、參數及輸出以 `./scripts/tailor.ps1 <command> --help` 為準，不猜測未確認的 CLI。
- 包裝腳本提供 `setup`、`doctor`、`engine`、`inspect`、`compare`、`register`、`verify-native`、`package-vts`、`smoke`；`engine` 子命令透傳引擎 CLI。依本次任務選用最小必要命令，不把 smoke 或其他檢查當成視覺驗收。
- 涉及引擎建模和畫面比對時讀[製作與檢查](references/production-and-qa.md)。

## 共通不變條件

- 原圖是造型、臉部錨點、比例及材質的權威。鎖定眼睛、瞳孔、眉、鼻、嘴、臉緣等臉部錨點；只在目標確實要求時變更，並用來源疊圖核對。
- 優先由原像素拆件；需要補遮擋時，以 `image` 補足原圖未畫出的部分，不以拉伸、複製可見像素或色差選取挖洞假裝完成。任何 Python 或其他程式化圖像編修，都必須有本次使用者對該編修方式與範圍的明確授權；過往任務的允許不是永久授權，也不可推廣成所有使用者的預設。
- source asset 依公開 API／CLI 建立與修改，並遵守 current revision guard。canonical 專案資料不可手改；immutable reference 為每個素材各自綁定，frame 的 sourceRect 必須和其 source 對齊。
- 把資料驗證、Core／atlas 離線畫面與 VTS 實機結果分開陳述。若 Editor 尚未另存、VTS 未實際目視或擷取失敗，直接標明狀態與證據邊界，不推論通過。


## 技能更新（選用維護）

Once per session when this Skill is invoked and Python/network access is permitted, run `python <actual-skill-root>/scripts/skill_update.py check --automatic`. Only mention UPDATE_AVAILABLE once; otherwise continue silently. The Skill installation is a junction to a full repo, not an isolated managed copy. /update only verifies and stages a release, never replaces a junction, git checkout, runtime, character project or VTS data. For explicit /update-check, /update, /rollback, /doctor, /upstream-check or channel selection, read SKILL-MAINTENANCE.md. The updater Doctor is separate from `tailor.ps1 doctor`; run the latter for engine/runtime verification. Never auto-install in the active session. No telemetry.
