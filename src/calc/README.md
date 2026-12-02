# 微積分母版（草稿區，尚未納入 6 套母版）

目前倉庫正式只有 6 套母版：普化 Ch6／普生 × P1／TT／TSn。這個資料夾先放微積分三份母版的文字原始碼，等使用者決定是否加成第 7–9 套，才接進資料區（biology-rerun-pack）與驗收程式（src/ingest/validate.py）。在那之前，build.yml 不會自動重畫微積分 PDF，驗收也不會檢查它；目前的 PDF 是 Claude 手動產生後放在 pdf/。

calcdata.py：三份母版資料。P1＝PR22 personal reality（22 題）、TT＝TTa KMU exercise 精選（20 題）、TSn＝TSn2 模擬（單選 20＋計算 2）。族碼 F1–F14 沿用 EE 62 筆，錯誤類型取自微積分錯因帳本。

mother_calc.py：產生器。讀 calcdata.py，輸出 calc_template_P1／TT／TSn.pdf 與 calc_templates_all.txt（含正解）。共用 ../chem6/pr5d_lib.py 的版面。

katex_batch.js：用 node 的 katex 套件把 $…$ 數式先算成 HTML。

本機執行：npm install katex，再 python3 mother_calc.py（需要 google-chrome 與 pdfinfo）。輸出在 out/。

pdf/：calc_template_P1／TT／TSn.pdf（各 4 頁，A4 橫式）與 calc_templates_all.txt（含 TSn2 正解 DAEBBEBAEDAEBADCAEBB）。
