# second-brain-template

用 AI Agent 建立自己的第二大腦：一個放在你電腦上、同步到雲端、任何一家 Agent 都讀得懂的知識庫。不分領域，不需要會寫程式。

> **建置中。** 知識庫範本（`vault/`）可以用了；安裝教材（`playbook/`）寫到第 4 站，之後的站還在寫。

## 做完會得到什麼

- 一個用純文字（Markdown）存的知識庫，檔案在你自己的電腦上，不綁任何一家公司。
- 一套給 AI 的規則：敏感資料不送雲端、AI 寫的內容一律標成草稿、查不到來源就寫「來源未載，待補」。
- 一個固定流程：丟素材 → AI 整理成摘要 → AI 提案 → **你核准** → 建卡 → **你審核**。
- 換一家 Agent、換一個對話視窗、隔半年回來，都接得上。

## 現在有什麼

| 資料夾 | 內容 | 狀態 |
|---|---|---|
| [`vault/`](vault/README.md) | 知識庫範本：資料夾結構、給 AI 的規則、七份作業流程、檢查表、格式檢查程式、3 張示範卡 | 可用 |
| [`playbook/`](playbook/README.md) | 從什麼都沒裝，到第一張卡片入庫、雲端同步完成，每一步按哪裡 | 第 0 到 4 站已寫；第 5 站之後撰寫中 |
| `AGENTS.md` | 給「帶你安裝的 Agent」看的規則 | 可用 |

## 從哪裡開始

照 [playbook](playbook/README.md) 一站一站做，從[第 0 站：開始前](playbook/00-開始前.md)開始。每一步寫了按哪裡、會看到什麼、卡住怎麼辦。

已經熟悉這些工具的話，四步就能試：

1. 按這一頁上方綠色的 **Code** 按鈕 → **Download ZIP** → 解壓縮。不需要會 Git。
2. 把裡面的 `vault` 資料夾複製到電腦上一個固定的位置。不要放進已經被 OneDrive 或 iCloud 同步的資料夾。
3. 用 [Obsidian](https://obsidian.md/) 打開：**Open folder as vault** → 選那個資料夾 → 點開 `MOC 總圖`。
4. 用你的桌面版 AI Agent 開啟同一個資料夾，請它：「讀 AGENTS.md，用五句話告訴我你要遵守的規則。」

## 使用前請知道

- 可以認出特定人的資料、別人的錄音、保密或未公開的內容，**不要放進雲端 AI**。不確定就當敏感。
- AI 產出的內容都是草稿，你看過才算數。
- 規則檔是對 AI 的要求，不是強制。AI 可能忘記或曲解，所以流程裡留了三個一定要人決定的關卡：核准提案、審核草稿、核准刪除。
- 各家 Agent 與第三方服務的介面、額度、價格會變，以官方頁面為準。
- 目前只在 Windows 實測過，而且安裝軟體的步驟還沒有在全新的電腦上操作過。Mac 的步驟都還沒有實測。每一站的最後有查核紀錄，寫明哪些實測過。
- 部分文字由 AI 協助起草，經人工審閱。

## 這份教材的來源

改寫自 2026 年 12 月的講座教材 [ot-ai-resources](https://github.com/matt-ye/ot-ai-resources)，拿掉特定領域的內容。

「把知識寫成一篇篇 Markdown、由 AI 維護、人負責挑資料與判斷」的做法來自 Andrej Karpathy 2026 年 4 月公開的 LLM Wiki：

- Karpathy, A. (2026, April 4). *LLM wiki* [GitHub Gist]. https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f

## 自動測試

每次推送到 `main`、每個 PR，GitHub Actions 會在 Windows 與 Linux 上跑知識庫的格式檢查（設定在 `.github/workflows/tests.yml`）。測試不連外網，不需要任何金鑰。

## 授權

作者：葉淨維（Matt Ching-Wei Ye）

- 程式碼：[MIT](LICENSE)。包含 `.py`、`.ps1`、`.yml`、設定用的 `.json`
- 文件與範例內容：[CC BY-NC 4.0](LICENSE-docs)。包含 `.md`、`.csv`、圖、示範卡與作業流程

發現錯誤或連結失效，歡迎開 Issue。
