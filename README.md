# AI Wardrobe｜專屬衣帽間

**給角色一張定妝照，讓喜歡的造型下次還能穿。**<br>
YC AI Studio · v0.1.0 · 繁體中文 · MIT

> 「替她挑一套週末去海邊的衣服，姿勢也隨機。」<br>
> 「外套保留，換成側身回頭。」<br>
> 「收！」

AI Wardrobe 把人物參考、服裝、動作與場景分開處理。支援生圖的聊天環境可以試穿，確認喜歡後匯出 JSON 穿搭卡。跨對話時由你帶回卡片和照片。模型可能改變臉型或衣服細節，請自行檢查結果。

## Codex 專用｜複製這一句

> 請從 https://github.com/yuchenwung838-debug/ai-wardrobe 安裝 AI Wardrobe，依 INSTALL.md 完成設定並實測圖庫。

需要能執行命令的 Codex、Codex CLI、Python 3.10+ 與網路。主機可能要求確認。已有原始碼可直接執行 python install.py --check。安裝器會加入 virtual-fitting 技能和公開圖庫，保留既有設定。詳見 [安裝與移除](INSTALL.md)。

完成後開新對話，附角色照，說「用 virtual-fitting 幫我隨機換裝」。貼上指令即可開始安裝，圖片生成視你的帳號及工具而定。

## 先試一張卡，不需要帳號

1. 下載原始碼並解壓縮。用瀏覽器開啟 [closet.html](closet.html)，點「試用範例」。
2. 點「重穿指令」，複製到支援圖片生成的聊天中。附上自己的角色圖，或先說「建立一位虛構成年旅行作家，短捲髮、圓框眼鏡，拍一張自然光定妝照」。
3. 試穿後下載卡片。重新開啟頁面，點「匯入 JSON」即可找回造型。可以用 [海風薄荷](examples/mint.json) 測試。
4. 關閉前點「下載整個衣櫃」。頁面不自動保存，單次管理最多 200 套。卡片只含文字及編號，角色照與試穿照片請另外保存。

## 在聊天中使用

| 入口 | 需要什麼 | 可用功能 |
| --- | --- | --- |
| 外掛 | 支援 Agent Plugins 與遠端 MCP 的環境 | 圖庫選衣、選姿勢、試穿指令、收藏卡 |
| 純文字 | 把 [完整指令](gpt/Instructions.txt) 貼到新對話 | 自備照片或由模型設計穿搭、收藏卡 |
| 離線衣櫃 | 瀏覽器 | 匯入、去重、重穿指令、匯出 |

**外掛安裝**　取得發行包 ai-wardrobe.zip 或執行下方建置。支援匯入外掛的客戶端請選這份 ZIP。若使用 ChatGPT 的 Plugin Creator，可附上此外掛 ZIP，要求「將這個套件建立為我的私人外掛」，再從私人外掛頁啟用。新開對話選取 AI Wardrobe，要求查詢服裝和姿勢，核對回傳的素材編號。請勿把原始碼 ZIP 當成外掛安裝。

**MCP 用戶端**　若只支援遠端 MCP，可參考 [mcp.json](ai-wardrobe/mcp.json) 新增 Streamable HTTP 服務 https://ai-pose-gallery.anhao.app/mcp ，搭配 [技能指令](ai-wardrobe/skills/virtual-fitting/SKILL.md)。不需要提供私人帳密。第三方服務可用性會變動。若只回傳文字，可改用自備圖片。生圖需要聊天平台本身提供該能力。

**舊版 GPT**　OpenAI 已公告自訂 GPT 退場。仍有編輯權限者可參考 [設定稿](gpt/Setup.md) 與[官方說明](https://help.openai.com/en/articles/8554397-creating-and-editing-gpts)。沒有內建 Actions 轉接服務。

## 收藏方式

說「收」後，將回覆中的單張 JSON 貼進離線衣櫃或匯入附件。標題與服裝描述必填。動作、場景、角度可留空字串。若為自備造型，兩個來源 ID 使用 null。相同服裝可保存多個姿勢。離線頁只合併內容完全相同的卡片。

## 開發與發行

在專案根目錄使用 Python 3.10+ 與 Node.js 18+，不需安裝第三方套件。

~~~sh
python tools/build.py
node tools/test.js
# 選用，會連到第三方圖庫
python tools/smoke.py
~~~

編輯技能後重新建置，會同步產生 GPT 指令和範例。dist/ai-wardrobe.zip 是外掛，dist/ai-wardrobe-source.zip 是 GitHub 原始碼包。打包器與 .gitignore 採檔案白名單，新增公開檔案時應同步更新兩處。請只發布本專案目錄。發布前檢查 git status，另將外掛 ZIP 附到 GitHub Release。

[隱私與素材使用](PRIVACY.md) · [MIT 授權](LICENSE) · [AI Pose Gallery 原專案](https://github.com/anhao/ai-pose-gallery-zh)
