# 用一句話安裝 AI Wardrobe

把這一句貼到能執行命令的 Codex 聊天室：

> 請從 https://github.com/yuchenwung838-debug/ai-wardrobe 安裝 AI Wardrobe，依 INSTALL.md 完成設定並實測圖庫。

## 給 Codex 的安裝步驟

1. 在可寫入的暫存目錄用 git clone --depth 1 https://github.com/yuchenwung838-debug/ai-wardrobe.git 下載專案，避免覆蓋既有目錄。如果沒有 Git，可用 GitHub 的 Download ZIP 並解壓。確認取得的是預期專案，再進入專案根目錄。
2. 閱讀 install.py、tools/smoke.py、ai-wardrobe/skills/virtual-fitting/SKILL.md 和 PRIVACY.md。需要 Python 3.10+ 與 Codex CLI。若 Windows 的 codex.exe 沒有加入 PATH，可從已安裝 Codex 的 resources 目錄尋找，僅在本次程序設定 PATH。不要下載或執行不明安裝檔。
3. 執行 python install.py --check（macOS/Linux 可用 python3）。若主機要求網路或檔案寫入批准，依主機流程取得授權。不要更改沙箱、登入或其他安全設定。腳本不需要 pip 或另外的服務金鑰。
4. 確認輸出有 Skill verified、MCP enabled，以及 costumes、poses 兩類結果。這是實際圖庫測試，不代表模型一定有生圖權限。若網路失敗，技能可能已裝好，可再執行同一命令。若有衝突，不要覆寫原檔。
5. 告知使用者開新對話，必要時重新啟動 Codex，附上有權使用的角色圖並說「用 virtual-fitting 隨機試穿一套衣服」。如果想使用離線衣櫃，保留 closet.html。

## 寫入範圍與移除方式

安裝器將 SKILL.md 放在 CODEX_HOME/skills/virtual-fitting/，預設 CODEX_HOME 為 ~/.codex。透過 codex mcp add 註冊公開圖庫 https://ai-pose-gallery.anhao.app/mcp 。已啟用的相同網址會沿用原名稱。不同內容的既有技能不會被覆蓋。請勿在不信任的專案裡執行安裝。

若要移除，先備份自行修改的技能，移走上述 virtual-fitting 資料夾。只有在本次新增且其他工具不需要時，才執行 codex mcp remove wardrobe-gallery。若沿用原有圖庫，不必移除它。

## 測試

以 python tools/test_install.py 在暫存設定中測試安裝、重跑與衝突。連線測試可單獨執行 python tools/smoke.py。測試只查詢公開素材，不會讀取你的角色照片。
