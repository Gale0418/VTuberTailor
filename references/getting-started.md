# 開始使用

## 直接在 Cubism 製作

先開啟 Live2D Cubism Editor，另存工程副本。只有立繪時先看[拆件](source-art-and-parts.md)，已有模型就從[三分之四側臉](large-angle-turns.md)開始。純閱讀與手動綁定無須安裝下面的工具。

## 把這份指南裝成 Codex Skill

Windows 上在倉庫根目錄用 PowerShell 7.4 以上版本執行 `./scripts/install_skill.ps1`。它建立指向本機目錄的連結，遇到現有的其他安裝會停止。重新開啟 Codex 後可用 `$vtuber-tailor`。請將倉庫放在穩定的位置。

## 要比較原畫與回正畫面

需要 Python 3.12 以上。以下命令在倉庫根目錄執行，會把 Pillow、NumPy 安裝到專案的 `.runtime/python` 虛擬環境。

```powershell
./scripts/tailor.ps1 setup
./scripts/tailor.ps1 doctor --json
./scripts/tailor.ps1 smoke
```

- 若有多個 Python，可在第一次設定時加 `-PythonPath '完整的 Python 執行檔路徑'`。既有虛擬環境會沿用。需要更換版本時先備份並移開舊環境。
- `doctor` 會檢查影像套件能否載入，並列出選用的 Node.js。`smoke` 用合成圖片測試相同畫面及已知的單像素差異。加 `--output ./work/qa-demo` 可把報告和圖片留在一個新目錄。
- 實際角色請看[固定機位與疊圖](production-and-qa.md)。只有 Python 時，可在自己的虛擬環境執行 `python -m pip install -r requirements-lock.txt`，再直接執行 `python scripts/smoke.py`、`python scripts/inspect_rgba.py` 或 `python scripts/compare_overlay.py`。

## 其他選用工具

| 需求 | 工具與條件 |
| --- | --- |
| 量測上衣、裙襬和胸章 | [座標格式與範例](garment-check.md)。`python scripts/check_garment_motion.py --help` 只用標準庫。 |
| 整理已匯出的模型 | [VTS 打包與隔離試播](migration-and-vts.md)。用 Node.js 24 執行 `node scripts/package_vts.mjs --help`，不需 npm 安裝。PowerShell 可用 `VTUBERTAILOR_NODE` 環境變數指定執行檔。 |
| 開發與回歸測試 | 設定 Python 環境並準備 Node.js 24 後執行 `./scripts/test.ps1`。兩個獨立網格函式庫位於 `lib/`，分別檢查關鍵形資料及網格重新投影。介面範例見 `tests/keyform-store.test.js` 和 `tests/web-grid-reproject.test.mjs`，兩者都不會寫入 Editor。 |

## 使用過早期版本

0.3.0 專注在 Cubism 製作與檢查。早期的 `engine`、`register`、`verify-native` 和桌面預覽程式不再隨附。`smoke` 現在只驗影像工具。若舊工程仍需早期的引擎格式或匯出器，保留原安裝、素材和相依環境，在另一個資料夾使用新版。請先確認能重開和匯出，再自行決定是否退役舊環境。[歷史版本及來源](../NOTICE.md)
