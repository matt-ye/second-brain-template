# vault：你的知識庫

這個資料夾就是知識庫本體。把它複製到你電腦上一個固定的位置，用 Obsidian 的「Open folder as vault」打開，再用你的 AI Agent 開啟同一個資料夾。

## 快速導覽

| 你想找 | 在哪裡 |
|---|---|
| 入口地圖 | `MOC 總圖.md` |
| 給 AI 的規則 | `AGENTS.md`（`CLAUDE.md` 只有一行，用來匯入它） |
| 丟新素材的地方 | `1_input/` |
| 知識卡 | `cards/` |
| 作業流程 | `sop/`，入口是 `SOP 目錄.md` |
| 檢查表 | `checklists/` |
| 格式檢查程式 | `scripts/` |

## 格式檢查

AI 寫進 `cards/` 的卡片要過格式檢查：必填欄位、斷掉的連結、檔案編碼。

- **Claude Code**：存檔後自動檢查，設定在 `.claude/settings.json`。Mac 要先把 `.claude/settings.mac.json` 的內容換進去。
- **其他 Agent**：`AGENTS.md` 要求它寫完卡片後執行 `scripts/check_cards.py`。這是要求，不是強制，偶爾自己跑一次確認。

自己檢查的方法：在這個資料夾開終端機，Windows 輸入 `python scripts/check_cards.py`，Mac 輸入 `python3 scripts/check_cards.py`。需要先安裝 Python 3。

格式檢查只看欄位和連結，不知道內容對不對。內容要你自己審。

## 這裡附了什麼

- 3 張示範卡，講怎麼用這個知識庫，都標成 AI 草稿，讓你練習審核。
- 1 份公開等級的練習素材，第一次建卡用。
- 1 份完全虛構的員工考核表，練習判斷資料等級用。

## 授權

程式 MIT、文件 CC BY-NC 4.0，見 repo 根目錄的 `LICENSE` 與 `LICENSE-docs`。
