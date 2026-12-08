# 普化 Ch6｜觸覺修飾碼（6A–6G，精選 48 題）

產物：`packs/chem6/卷/chem6_觸覺修飾碼_6A-6G.pdf`（14 頁）與 `_呼叫點.json`（48 個最小場景呼叫點）。

| 檔 | 內容 |
|---|---|
| `data.py` | 7 區、48 題：錨、讀法、選項、虛擬字跡（框、推、刪、收）、每區的模組場景與讀數 |
| `calls.py` | 每題一個呼叫點：▶ 時刻（某人在現實裡碰到的那一刻）＋讀數 |
| `build.py` | 排版：左欄程式（深酒紅元語言、純黑對象語言，6.9 pt），每題下方縮排一段虛擬字跡；右半全空給人改，不印任何記號；頁底空白用縮排線填呼叫點，高度由第一次排版的 PDF 量出 |
| `hl.py` | 語法上色 |

## 重排
```
cd src/chem6/觸覺修飾碼
mkdir fonts && cd fonts && npm pack lxgw-wenkai-tc-webfont @fontsource/caveat \
  && for f in *.tgz; do mkdir -p x_${f%.tgz}; tar xzf $f -C x_${f%.tgz}; done && cd ..
python3 build.py          # 需要 google-chrome、poppler-utils、pypdf、Noto CJK
```
字型（霞鶩文楷 TC、Caveat）不進版本庫。`out/`、`fonts/` 已列入 .gitignore。

## 人怎麼用
虛擬字跡是 AI 寫的初稿：框＝題幹原文，一句＝機制或算式，劃線＝刪去的選項附理由，∴＝收尾。人只在不同意的地方動筆；改過的地方就是下一份 P₂ 的出題處。
