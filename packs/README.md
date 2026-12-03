# 多重回跑包

拿卷請開[水龍頭](https://petrock4399.github.io/claude-rerun-pack/packs/)。

原有兩包：[突變引擎 DLC｜七科 TTb](https://claude.ai/artifact/HVQtbmcEPWT34G1Ju8LPNh)、[普生四卷圖文](../index.html)。以下每科一包：pack.json 記母版、回跑虛擬碼、機會產量；卷/ 由驗收流程自動堆入。

## 普生｜[普生四卷圖文回跑包](bio/README.md)｜已檢閱

母版：[P1](../subjects/bio/templates/bio_template_P1.pdf)、[TTa](../subjects/bio/templates/bio_template_TTa.pdf)、[TSn](../subjects/bio/templates/bio_template_TSn.pdf)｜回跑虛擬碼：有｜機會產量：7｜最小場景：9 站

| 卷 | 答案 | 填好的母版 |
|---|---|---|
| [bio_P2_01](bio/卷/bio_P2_01.pdf) | [答案](bio/卷/bio_P2_01_key.txt) | [json](bio/卷/bio_P2_01_filled.json) |
| [bio_P1_full_20261202](bio/卷/bio_P1_full_20261202.pdf) | [答案](bio/卷/bio_P1_full_20261202_answers.pdf) | — |

## 微積分｜[微積分回跑包](calc/README.md)｜已檢閱

母版：[P1](../src/calc/pdf/calc_template_P1.pdf)、[TT](../src/calc/pdf/calc_template_TT.pdf)、[TSn](../src/calc/pdf/calc_template_TSn.pdf)｜回跑虛擬碼：有｜機會產量：7｜最小場景：9 站

| 卷 | 答案 | 填好的母版 |
|---|---|---|
| [calc_P2_zip_20261202](calc/卷/calc_P2_zip_20261202.pdf) | [答案](calc/卷/calc_P2_zip_20261202_key.txt) | [json](calc/卷/calc_P2_zip_20261202_filled.json) |
| [calc_P2_03](calc/卷/calc_P2_03.pdf) | — | [json](calc/卷/calc_P2_03_filled.json) |
| [calc_P2_02](calc/卷/calc_P2_02.pdf) | — | [json](calc/卷/calc_P2_02_filled.json) |
| [calc_P2_01](calc/卷/calc_P2_01.pdf) | — | [json](calc/卷/calc_P2_01_filled.json) |

## 普化 Ch6｜[普化 Ch6 回跑包](chem6/README.md)｜已檢閱

母版：[P1](../subjects/chem6/templates/chem6_template_P1.pdf)、[TTa](../subjects/chem6/templates/chem6_template_TTa.pdf)、[TSn](../subjects/chem6/templates/chem6_template_TSn.pdf)｜回跑虛擬碼：有｜機會產量：7｜最小場景：10 站

| 卷 | 答案 | 填好的母版 |
|---|---|---|
| [chem6_P2_zip_20261202](chem6/卷/chem6_P2_zip_20261202.pdf) | [答案](chem6/卷/chem6_P2_zip_20261202_key.txt) | [json](chem6/卷/chem6_P2_zip_20261202_filled.json) |
| [chem6_P2_01](chem6/卷/chem6_P2_01.pdf) | [答案](chem6/卷/chem6_P2_01_key.txt) | [json](chem6/卷/chem6_P2_01_filled.json) |

## 新卷的最小場景：先形式上，解過才算驗證（2026-12-03）

- 新卷一排版就自動掛上水龍頭：卷、答案、填好的母版、純文字、這張卷的最小場景（共同 @ 骨架，題目依機制自動掛到各站）、逐題最小場景（卷上每題最後一行）、考卷修飾現實頁。
- 這時的最小場景標「形式上，待 Claude 解一次」：只保證每題都掛得上某個 @，不保證那一站真的派得上用場。
- Claude 解過一次後寫 `packs/<科>/卷/<卷名>_解.json`（`{"日期": "…", "解者": "Claude", "結論": "一句話：哪些站派得上用場、哪些題掛錯站"}`），水龍頭就改標「已驗證」；掛錯站的題寫進該包的 自動改版.md。
