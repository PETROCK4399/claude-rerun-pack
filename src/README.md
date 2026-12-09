# src｜原料與自動建置

這裡放**原料**（題目資料、排版程式），PDF 與 .txt 是由程式畫出的**成品**。

## 誰的檔案歸誰
| 擁有者 | 範圍 | 自動建置會不會動 |
|---|---|---|
| Claude | `src/chem6/`，以及 `subjects/chem6/templates/`、`subjects/chem6/examples/` 裡的 8 個 chem6 檔 | 會，由 `src/chem6/build.py` 重畫 |
| ChatGPT | `subjects/bio/examples/bio_P2_P1_*`（範本二），以及之後 ChatGPT 交的任何檔案 | **永遠不會** |
| 使用者 | `README.md`、`HANDOFF_ChatGPT.md`、`index.html`、其餘檔案 | 不會 |

三道保險：
1. `build.py` 只寫 `CLAUDE_OWNED` 白名單裡的 8 個路徑。
2. 工作流程只 `git add` 這幾個路徑，不用 `git add -A` 整個倉庫。
3. `guard.py` 在提交前列出所有變動；只要有一個不屬於 Claude，整次建置失敗、什麼都不提交。

## 怎麼用
- 改 `src/chem6/` 裡的資料或程式，推上 main ≙ GitHub Actions 自動重畫 PDF、跑 `tools/check.py chem6`、守門、提交。
- Claude 沒有 git 權限時，把原料打包成 `claude-inbox.zip` 放在倉庫根目錄（只能含 src/ 與 .gitignore），Actions 會自動解開再建置。
- 本機：`python3 src/chem6/build.py`（需要 google-chrome、poppler-utils、Noto CJK 字型）。

## 四支柱（各科共用）
`src/四支柱.py`：for-zip、if-elif-andOnlyIf、for x in 軸、@dataclass（題、對照、模組、回報）。同一份資料兩個用途：生成人類考卷（對照的五條 assert 過了才准出卷，轉P2() 交給 p2mc），以及生產最小場景（模組＋讀數交給子代理，交回 回報）。`python3 src/test_四支柱.py` 跑普化、普生各一組與擋下的例子。
