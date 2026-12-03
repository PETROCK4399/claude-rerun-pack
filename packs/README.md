# 多重回跑包

拿卷請開[水龍頭](https://petrock4399.github.io/claude-rerun-pack/packs/)。

原有兩包：[突變引擎 DLC｜七科 TTb](https://claude.ai/artifact/HVQtbmcEPWT34G1Ju8LPNh)、[普生四卷圖文](../index.html)。以下每科一包：pack.json 記母版、回跑虛擬碼、機會產量；卷/ 由驗收流程自動堆入。

## 普生｜[普生四卷圖文回跑包](bio/README.md)｜已檢閱

母版：[P1](../subjects/bio/templates/bio_template_P1.pdf)、[TTa](../subjects/bio/templates/bio_template_TTa.pdf)、[TSn](../subjects/bio/templates/bio_template_TSn.pdf)｜回跑虛擬碼：有｜機會產量：7｜最小場景：9 站

| 卷 | 答案 | 填好的母版 |
|---|---|---|
| [bio_P2_02](bio/卷/bio_P2_02.pdf) | [答案](bio/卷/bio_P2_02_key.txt) | [json](bio/卷/bio_P2_02_filled.json) |
| [bio_P2_01](bio/卷/bio_P2_01.pdf) | [答案](bio/卷/bio_P2_01_key.txt) | [json](bio/卷/bio_P2_01_filled.json) |
| [bio_P1_full_20261202](bio/卷/bio_P1_full_20261202.pdf) | [答案](bio/卷/bio_P1_full_20261202_answers.pdf) | — |

## 微積分｜[微積分回跑包](calc/README.md)｜已檢閱

母版：[P1](../src/calc/pdf/calc_template_P1.pdf)、[TT](../src/calc/pdf/calc_template_TT.pdf)、[TSn](../src/calc/pdf/calc_template_TSn.pdf)｜回跑虛擬碼：有｜機會產量：7｜最小場景：9 站

| 卷 | 答案 | 填好的母版 |
|---|---|---|
| [calc_P2_zip_20261202](calc/卷/calc_P2_zip_20261202.pdf) | [答案](calc/卷/calc_P2_zip_20261202_key.txt) | [json](calc/卷/calc_P2_zip_20261202_filled.json) |
| [calc_P2_04](calc/卷/calc_P2_04.pdf) | — | [json](calc/卷/calc_P2_04_filled.json) |
| [calc_P2_03](calc/卷/calc_P2_03.pdf) | — | [json](calc/卷/calc_P2_03_filled.json) |
| [calc_P2_02](calc/卷/calc_P2_02.pdf) | — | [json](calc/卷/calc_P2_02_filled.json) |
| [calc_P2_01](calc/卷/calc_P2_01.pdf) | — | [json](calc/卷/calc_P2_01_filled.json) |

## 普化 Ch6｜[普化 Ch6 回跑包](chem6/README.md)｜已檢閱

母版：[P1](../subjects/chem6/templates/chem6_template_P1.pdf)、[TTa](../subjects/chem6/templates/chem6_template_TTa.pdf)、[TSn](../subjects/chem6/templates/chem6_template_TSn.pdf)｜回跑虛擬碼：有｜機會產量：7｜最小場景：10 站

| 卷 | 答案 | 填好的母版 |
|---|---|---|
| [chem6_P2_zip_20261202](chem6/卷/chem6_P2_zip_20261202.pdf) | [答案](chem6/卷/chem6_P2_zip_20261202_key.txt) | [json](chem6/卷/chem6_P2_zip_20261202_filled.json) |
| [chem6_P2_02](chem6/卷/chem6_P2_02.pdf) | [答案](chem6/卷/chem6_P2_02_key.txt) | [json](chem6/卷/chem6_P2_02_filled.json) |
| [chem6_P2_01](chem6/卷/chem6_P2_01.pdf) | [答案](chem6/卷/chem6_P2_01_key.txt) | [json](chem6/卷/chem6_P2_01_filled.json) |

## 卷冊、@ 紀錄與 AI 樣本（2026-12-03）

- `packs/卷冊.json`：每張卷屬於哪個學期、哪次段考（預估四年每科約 72 張：備考 3 張 × 3 次段考 × 2 學期 × 4 年）。新卷自動標成「目前」；換段考時改「目前」。
- `packs/樣本.json`：真實生活裡的 @ 紀錄，一筆 `{"日期", "科", "站", "呼叫者": "人" 或 "AI樣本", "結果": "照做" / "沒照做" / "忘了 @", "經驗": 一句話}`。事後補 @ 也算數，忘了 @ 也記。
- 某一站連續三次段考都沒有人 @，有兩種可能：觸發寫得不像現實（認不出來），或沒人願意 @。這時 AI 自己充當樣本：依使用者說過的生活經驗跑一次那一站，記成 AI樣本，並改寫 ▶ 觸發或換掉這一站。
- AI 要主動問使用者的生活經驗：使用者想讓考卷透過最小場景修飾生活時，就是最好的時機，多問。
