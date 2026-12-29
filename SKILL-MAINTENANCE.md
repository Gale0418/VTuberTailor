# 維護 VTuberTailor

本 Skill 用 checkout 模式，Windows 安裝可透過 junction 連回原始碼。更新器只查詢與驗證已發布的 Skill 套件，工作中的工程、虛擬環境與 VTS 資料不會一起更新。GitHub 的 main 可能比最新 Release 新，請核對版本。

| 需求 | 在根目錄執行 |
| --- | --- |
| 查更新 | `python scripts/skill_update.py check` |
| 選擇頻道 | `python scripts/skill_update.py channel stable`，另可選 beta 或 dev |
| 更新器診斷 | `python scripts/skill_update.py doctor` |
| 經授權後下載並驗證 | `python scripts/skill_update.py update --yes` |

驗證包含 GitHub Release 提供的 SHA-256、包內各檔案、專案與版本、路徑和大小。它沒有額外的發行者簽章。發布說明只供閱讀。新版不追蹤外部建模引擎，`upstream-check` 會回傳 `NOT_CONFIGURED`。

## 切換與回復

把新版本放在另一個目錄。先記錄原連結的實際目標，備份角色、工程和本機設定。依[指南](references/getting-started.md)驗證新版。舊工程仍要用舊版命令時保留原環境。確認使用者授權並關閉使用此 Skill 的程序後，才切換安裝連結。安裝腳本遇到已有的不同目的地會停止。要回復就重新連回先前記錄的目標。勿以自動覆寫、硬重設或刪除工作目錄處理更新。

## 發布前

同步 `SKILL.md` 與 `skill-update.json` 的版本。從乾淨 checkout 執行測試、更新器自測與封裝。

```powershell
./scripts/test.ps1
python scripts/skill_update.py self-test
python scripts/skill_update.py doctor
python scripts/skill_update.py package --repo-root . --out dist/skill-vtuber-tailor.zip
```

逐檔核對套件清單及雜湊，確認沒有角色資料、快取或第三方專案。只有明確要求發行時才在預設分支手動執行發布工作流程，使用未占用的 `skill-vX.Y.Z` 標籤。
