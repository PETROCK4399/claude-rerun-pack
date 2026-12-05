# 微積分母版（草稿區，尚未納入 6 套母版）

ChatGPT 把每張新卷的 `data/calc/p2_NN.json` 交到資料倉庫。驗收流程每小時讀取，通過後排版為 `packs/calc/卷/calc_P2_NN.pdf`。試題卷固定兩頁，每題印兩個關鍵通式與一行 `∴` 填答。驗收報告在 `reports/data_calc.md`。[資料倉庫的 JSON 規格](https://github.com/PETROCK4399/chatGPT-rerun-pack/blob/main/data/README.md)

p2calc.py：讀一張卷的 JSON，排成 PDF 與 .txt。
validate_calc.py：驗收規則（20 題非選＋計一計二、第 n 格的族＝TT 第 n 題、P₁／TT／TSn 供題 7／7／6、不准有選項、讀法是問句、錨點 1–2 個且在題幹裡、`式` 須有兩個關鍵通式與一行以 `∴` 開頭的填答空格、數式排得出來）。終值放在「答」，不印在卷上。

calcdata.py、mother_calc.py：三份母版（P₁＝PR22、TT＝TTa、TSn＝TSn2）的產生器，PDF 在 pdf/。katex_batch.js：把 $…$ 數式先算成 HTML。

## 全卷（data/calc/full_<P1|TT|TSn>_NN.json）

只用一份母版、全部題號各出一題，格式照總則 2.1（有區、有 zip、有圖）。`validate_calc.py` 驗收，`p2calc.py` 排版成 `packs/calc/calc_FULL_<母版>_NN.pdf`。

- `title` 要有「全卷」；`全卷`：`P1`／`TT`／`TSn`。
- `zones`：照母版的區號與題號，每區 `{"id", "名", "qs": [印出順序], "zip": [[a, b]], "圖": {"y", "x": [...], "f", "xr", "xv"} 或 null}`。
- 兩題以上的區至少一組 zip；zip 兩題讀法相同、錨點不同。母版有圖的區要給 `圖`，且至少一題題幹寫「如圖」。
- 每題欄位同 P₂（`母`、`讀`、`錨`、`題`、`核`、`場景`、`式` 三行、`答`；`核`、`場景` 的規則見總則第 2 節）；`母` 寫 PR01／TTa01／TSn01；`族` 可省略，自動取母版。
