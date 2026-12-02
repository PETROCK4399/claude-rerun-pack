# bio｜普生期末（Ch9、12、13、14、15、29、30）

先讀根目錄 `README.md`（總則），再讀本檔。本檔只規定這一科特有的東西。

## 1　範圍與作答串

- **作答串（Trace Aligned，第 n 題正解 ≙ 第 n 個字母）**：
  `ACECABCBBE ACCCDBBECD DCBDCAABBC BDACBDAACC BBBACAABBD`
- P₂ 題數：50 題選擇，正解是 E 時給五個選項。

## 2　三份母版

| 母版 | 內容 |
|---|---|
| P₁ | 50 題，16 區 |
| TTa | 41 題，13 區 |
| TSn | 50 題，15 區 |

注意：普生母版右欄的出題碼是**前一版**（區頭為 `錨／序列／zip／圖`，每題 `@題 … 新鎖 ≙ … ∴ □`），還沒有改成總則第 1 節的五欄位版。照舊版填即可；五欄位的意思相同：錨與序列＝① 區頭，@題＝② 序列，新鎖＝③ 增長，答案本的 + 行與 ⚑＝④ 樞紐、⑤ 對立。

新鎖（③ 增長）寫成題幹看得到的條件，也就是現實裡的 ▶ 呼叫點（總則 2.0.3）。普生的最小場景已寫在 [packs/bio/pack.json](../../packs/bio/pack.json)：P₁ 全卷 50 題落在 9 站（路邊水溝、鬼針草、傷口、明年），其中 18 題是介入題。

## 3　抽題表

- 第 n 題取自 P₁、TTa、TSn 其中一份母版的第 n 題，三份輪替 **17／17／16**。TTa 缺號由 P₁ 或 TSn 補；各模板封面「本模板供題」列出它供的題號。
- P₁：1 4 7 10 13 16 19 22 25 28 31 34 37 40 43 45 46
- TTa：2 5 8 12 14 17 20 23 29 32 35 38 41 44 47 48 50
- TSn：3 6 9 11 15 18 21 24 26 27 30 33 36 39 42 49

分 7 區（依章）：Ch9 Q01–08｜Ch12 Q09–14｜Ch13 Q15–20｜Ch14 Q21–28｜Ch15 Q29–34｜Ch29 Q35–42｜Ch30 Q43–50。

指定重跑某一份母版的全卷時（P₁ 50 題 16 區、TTa 41 題 13 區、TSn 50 題 15 區），照總則 2.1：區照母版、每個兩題以上的區至少一組 zip、母版有圖規格的區要畫圖並從圖出；使用下表的範本二，考卷為 A4 直式雙欄 4 頁。P₁ 全卷的正解用作答串，TTa／TSn 全卷用母版原鍵。

## 4　契約環與 ⚑ 錯誤類型

```
Ch9   [鄰節, 方向倒, 層級錯, 對象錯]
Ch12  ＋[計數錯]
Ch13  ＋[MI／MII 互換, 多加條件]
Ch14  ＋[少乘一次, 正反面互換, 分母沒改]
Ch15  ＋[性別互換]
Ch29  ＋[世代互換, 倍性錯]
Ch30  ＋[胚珠／子房互換]
```

⚑ 的類型用本章（含以前各圈）的突變名稱。⚑ 只指向誘答；刪去理由要說出那個誘答在生物上錯在哪。

## 5　本科特有規則

- 有判讀圖規格的區（例如 Ch13 每細胞的染色體／染色分體數），圖畫在區標頭下，至少一題寫 "In the figure"，用到縱軸原字。
- 生物題沒有算式要求；+ 行要寫出因果，不只重述答案。

## 6　檔案

| 檔案 | 內容 |
|---|---|
| [P₁ 母版](templates/bio_template_P1.pdf) · [TTa 母版](templates/bio_template_TTa.pdf) · [TSn 母版](templates/bio_template_TSn.pdf) | 三份母版 × 出題碼，各 6 頁 |
| [三份母版全文](templates/bio_templates_all.txt) | 種子題＋出題碼＋修飾器＋契約 |
| [範本一考卷 PDF](examples/bio_P2_50_quiz.pdf) · [逐欄挖錨文字版](examples/bio_P2_50_quiz.txt) | Claude，50 題，17／17／16，2 頁 |
| [範本一答案本 PDF](examples/bio_P2_50_answers.pdf) · [文字版](examples/bio_P2_50_answers.txt) | Claude，4 頁 |
| [範本二考卷 PDF](examples/bio_P2_P1_quiz.pdf) · [逐欄文字版](examples/bio_P2_P1_quiz.txt) | ChatGPT，P₁ 全卷 50 題，含判讀圖，4 頁 |
| [範本二答案本 PDF](examples/bio_P2_P1_answers.pdf) · [文字版](examples/bio_P2_P1_answers.txt) | ChatGPT，4 頁 |
| [範本三：Gemini 恢復風格](examples/bio_gemini_restore_Ch9.md) | Gemini，Ch9 Q01–Q08 解題：① 區頭＋全區總覽表＋逐題 ②–⑤ 拆解；答案本與解題講義可照這個風格寫 |
| [config.json](config.json) | check.py 參數 |

雙欄考卷的文字版依左欄、右欄接續，各欄保留原題序。

兩份範本由兩個不同的 AI 照回跑包做出。用 `check.py` 檢查：範本一全過；範本二有兩項不合現行規則——Q09、Q15、Q20 的讀法「每細胞含」不是問法（應寫成「每細胞含幾條」），Q09 錨點有三個。新作品照現行規則，不要照抄這兩處。

交卷檢查：`python tools/check.py bio 考卷.txt 答案本.txt`
