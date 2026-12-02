# 範本三｜Gemini 恢復風格（普生 Ch9，卷號 20261202-1000，Q01–Q08）

> 使用者指定收錄的解題風格：先寫 ① 區頭（if 區／elif zip／andOnlyIf 串），再一張全區總覽表（站、題號、yield、③ 增長 △、④ 樞紐 △▽、⑤ 對立 ⚑），最後逐題拆 ②–⑤。以下為 Gemini 原文，未改字。

已透過 8 個獨立對話，參照你附的 template_Ch6_P1 出題碼契約（① 區頭 → ② 序列 → ③ 增長 △ → ④ 樞紐 △▽ → ⑤ 對立 ⚑），將這份新卷 Ch9（卷號 20261202-1000，Q01–Q08）全部解完。
① 區頭（problem storing｜Open-A）
if 區 == "胞表受體定位(接收) ≙ G蛋白三聚體重組關閉 ≙ 局部cAMP獨立計量 ≙ 線性級聯外源救援定位 ≙ 穩態周轉通量(收支平衡) ≙ 去抑制性磷酸化開關 ≙ 雙向通量等倍與穩態比例分離 ≙ 凋亡膜包覆分裝"
elif zip == [("Q05", "Q07")]  # 穩態比例/濃度 ↔ 周轉通量（flux）
andOnlyIf 串 == "ACECABCB"   # 與 Trace Aligned 作答串完全一致

全區 8 題總覽表
| 站 | 題號 | yield | ③ 增長 △（鎖沿鏈移一站） | ④ 樞紐 △▽（核心式 ∴ 正解） | ⑤ 主要對立 ⚑ |
|---|---|---|---|---|---|
| 1/8 | Q01 | A | 缺中繼蛋白 → 總受體量相等但內化進囊泡 | 膜不通透配體只能結合胞表受體；內化降胞表可用數 → ∴ A | B/C 條件、D 層級 |
| 2/8 | Q02 | C | Gα 無法結合 AC → Gα 正常關但無法重組 Gβγ | Gα-GDP 支路 OFF，游離 Gβγ 支路持續 ON → ∴ C | A 對象、B 條件、D 必要 |
| 3/8 | Q03 | E | 全域連乘放大 → 空間隔離不可跨區合併 | \lfloor 18 \div 4 \rfloor + \lfloor 22 \div 4 \rfloor = 4 + 5 = 9 → ∴ E | A 條件、B 對象、C 手誤、D 層級 |
| 4/8 | Q04 | C | K2 激酶失活 → 補回活性 K2 逆向救援定位 | 補活性 K2 可恢復且無活性對照無效 → 下游正常、故障在活性 K2 之前或當下 → ∴ C | A 條件、B 方向、D 對象 |
| 5/8 | Q05 | A | PDE 單向加速終止 → 同穩態濃度以停產衰減反推通量 | 穩態下合成＝PDE 清除＝通量；停產後 A 流失快 → ∴ A 原通量高 → A | B 對象、C 方向、D 條件 |
| 6/8 | Q06 | B | 抑制激酶減弱級聯 → 磷酸酶移除抑制性磷酸解除煞車 | 去抑制位點磷酸＋無其他開關＋受質就緒 → 接力激酶立即磷酸化受質 → ∴ B | A 方向、C 對象、D 必要 |
| 7/8 | Q07 | C | 單邊抑激酶偏去磷酸 → 正反速率等倍加倍分離比例與通量 | 2v_{\text{phos}} = 2v_{\text{dephos}} 係數消去（比例維持 40%），循環通量 2J 加倍 → ∴ C | A 條件、B 對象、D 方向 |
| 8/8 | Q08 | B | 區分壞死 vs. 凋亡 → caspase 已切且膜完整但切不出碎片 | 執行型 caspase 啟動已完成、膜未破（非壞死），卡在出芽切下膜包覆小體 → ∴ B | A 條件、C 對象、D 方向 |
各題四思維模式完整拆解
Q01（站 1/8｜訊號接收與受體空間定位）
 * ② 序列：還原 inside vesicles away from the cell surface；鎖=["equal total receptor protein", "inside vesicles away from the cell surface", "membrane-impermeant hormone", "reaches both cultures equally", "begins at"]；def 讀法(): yield {"值": "A"}
 * ③ 增長 △：從「受體存在與否」移一站到「總受體量相同，但因內化儲存於囊泡而減少胞表有效受體」。
 * ④ 樞紐 △▽：≙ 膜不通透荷爾蒙只能作用於細胞表面受體，內化使胞表受體密度下降 → ∴ 等量第二波荷爾蒙抵達時，低反應組最先在細胞表面接收步驟落後 → A) reduced signal reception at the cell surface
 * ⑤ 對立 ⚑：
   * 錯 B = 條件：題幹明言 reaches both cultures equally，送達量相同。
   * 錯 C = 條件：題幹明言 equal total receptor protein，總受體合成量並未失敗。
   * 錯 D = 層級：核內轉錄屬下游反應層級，非最先分歧的起點（begins at）。
Q02（站 2/8｜G 蛋白雙支路關閉與三聚體重組）
 * ② 序列：還原 prevents GDP-bound Gα from rejoining Gβγ；鎖=["Gα hydrolyzes GTP normally", "its own effector switches off", "prevents GDP-bound Gα from rejoining Gβγ", "Free Gβγ independently activates a separate effector"]；def 讀法(): yield {"值": "C"}
 * ③ 增長 △：從「Gα 無法水解 GTP」移一站到「Gα 正常水解關閉，但 Gα-GDP 無法重組束縛 Gβγ」。
 * ④ 樞紐 △▽：≙ Gα 支路隨 GTP 水解關閉（OFF）；突變阻斷三聚體重組使 Gβγ 維持游離並持續活化獨立效應子（ON） → ∴ 僅 Gβγ 依賴性效應子維持活性 → C) the Gβγ-dependent effector only
 * ⑤ 對立 ⚑：
   * 錯 A = 對象：錯套舊題常見的 Gα 支路，忽略 Gα 自身效應子已關閉。
   * 錯 B = 條件：漏看前半 its own effector switches off 的已知條件。
   * 錯 D = 必要：誤以為 GTP 水解就能一併關掉所有支路，忽略 Gα-GDP 重組結合才是關閉 Gβγ 的必要條件。
Q03（站 3/8｜次級傳訊分子區室化計量）
 * ② 序列：還原 cannot be pooled across regions；鎖=["needs four cAMP molecules", "Two isolated regions", "18 and 22 cAMP molecules", "cannot be pooled across regions", "No complex shares bound cAMP"]；def 讀法(): yield {"值": "E"}
 * ③ 增長 △：從「全域總量線性換算」移一站到「兩區完全隔離、餘數不可跨區拼湊」的離散下取整限制。
 * ④ 樞紐 △▽：≙ 每複合體獨佔 4 分子 cAMP 且不可跨區合併，須分區下取整再加總 → ∴ \lfloor 18 \div 4 \rfloor + \lfloor 22 \div 4 \rfloor = 4 + 5 = 9（兩區各餘 2 個無法合拼） → E) 9
 * ⑤ 對立 ⚑：
   * 錯 A（10）= 條件：違反不可跨區合併條件，誤算 (18 + 22) \div 4 = 10。
   * 錯 B（5）= 對象：只算較大區域（\lfloor 22 \div 4 \rfloor = 5），漏計第一區的 4 個。
   * 錯 C（8）= 手誤：將 \lfloor 22 \div 4 \rfloor 誤算成 4，得出 4 + 4 = 8。
   * 錯 D（40）= 層級：混淆 cAMP 分子總數（40）與活化複合體數的計量層級。
Q04（站 4/8｜線性傳遞鏈的外源救援定位）
 * ② 序列：還原 adding active K2 restores expression；鎖=["linear sequence K1 → assembly step → active K2 → transcription factor", "adding active K2 restores expression", "an inactive K2 control does not"]；def 讀法(): yield {"值": "C"}
 * ③ 增長 △：從「單點突變順推結果」移一站到「外源補回活性 K2＋無活性對照」的逆向歸因邊界。
 * ④ 樞紐 △▽：≙ 補回活性 K2 即可恢復表現、無活性 K2 對照組無效 → ∴ 活性 K2 下游（轉錄因子、啟動子）皆正常，故障必在「產生活性 K2 之前或當下」（K1、assembly step 或 K2 活化皆可能，無法細分） → C) at or before generating active K2
 * ⑤ 對立 ⚑：
   * 錯 A = 條件：救援實驗只夠框出上游整段，不足以排除 assembly step 或 K2 活化而單獨鎖死 K1。
   * 錯 B = 方向：上下游方向判反；若下游轉錄因子壞掉，補活性 K2 也無法恢復。
   * 錯 D = 對象：啟動子在最末端，能恢復表現即證明啟動子未壞。
Q05（站 5/8｜cAMP 穩態濃度與周轉通量）
 * ② 序列：還原 A initially loses cAMP faster；鎖=["same steady cAMP concentration", "Production is then stopped in both", "A initially loses cAMP faster", "PDE breakdown is the only removal route", "Before shutoff, the turnover flux"]；def 讀法(): yield {"值": "A"}
 * ③ 增長 △：從「PDE 負責分解 cAMP」移一站到「同穩態濃度下，用停產瞬間衰減速率反推原先的收支周轉通量」。
 * ④ 樞紐 △▽：≙ 穩態時 合成速率 = PDE 清除速率 = 周轉通量，且 PDE 為唯一清除途徑 → ∴ 停產後 A 初始流失較快，代表停產前 A 的 PDE 清除與合成通量皆大於 B → A) higher in A
 * ⑤ 對立 ⚑：
   * 錯 B = 對象：把比較對象從動態通量（flux）錯換成靜態濃度（[cAMP]）。
   * 錯 C = 方向：因果方向顛倒，衰減慢代表清除與周轉通量較低而非較高。
   * 錯 D = 條件：誤解穩態條件——穩態是「淨變化率為 0」，不是「周轉通量為 0」。
Q06（站 6/8｜磷酸酶移除抑制性磷酸的去抑制開關）
 * ② 序列：還原 removes phosphate from this inhibitory site；鎖=["binds its substrate only when one site is unphosphorylated", "removes phosphate from this inhibitory site", "no other switch", "unmodified substrate is available"]；def 讀法(): yield {"值": "B"}
 * ③ 增長 △：打破「磷酸酶＝關閉訊號」的刻板反射，將鎖移到「抑制性磷酸化位點＋無其他開關＋受質就緒」。
 * ④ 樞紐 △▽：≙ 磷酸酶移除抑制性磷酸基使接力激酶恢復結合受質的能力，且無其他開關限制、受質已就緒 → ∴ 接力激酶立即活化並提高對受質的磷酸化 → B) increased substrate phosphorylation by the relay
 * ⑤ 對立 ⚑：
   * 錯 A = 方向：誤套磷酸酶一律關訊號，把去抑制後的活性方向看反。
   * 錯 C = 對象：把「加磷酸」錯配給磷酸酶（加磷酸的是接力激酶，磷酸酶只負責去磷酸）。
   * 錯 D = 必要：違反 no other switch 條件，硬加題幹未要求的前置 cAMP 上升。
Q07（站 7/8｜可逆磷酸化穩態比例 vs. 周轉速率）
 * ② 序列：還原 doubles both the phosphorylation and dephosphorylation rates；鎖=["At steady state 40% is phosphorylated", "doubles both the phosphorylation and dephosphorylation rates", "No enzyme is made or lost", "phosphorylated fraction and turnover"]；def 讀法(): yield {"值": "C"}
 * ③ 增長 △：從「單邊抑制激酶改變修飾比例」移一站到「正反速率同倍放大」，與 Q05 構成 zip 呼應——拆開穩態比例（看比值）與周轉速率（看絕對通量）。
 * ④ 樞紐 △▽：≙ 總酵素量守恆，原穩態 v_{\text{phos}}(40\%) = v_{\text{dephos}}(40\%)；正反速率同乘 2 後 2v_{\text{phos}} = 2v_{\text{dephos}} 兩側係數消去 → ∴ 新穩態磷酸化比例維持 40%，但雙向循環通量 J' = 2J 加快 → C) 40% and faster turnover
 * ⑤ 對立 ⚑：
   * 錯 A = 條件：漏看正反兩側同時加倍，只把磷酸化 ×2 算成 80%。
   * 錯 B = 對象：混淆穩態比例與周轉通量，誤以為比例不變則周轉不變。
   * 錯 D = 方向：誤將加倍效應單向推往去磷酸化，把 40% 折半成 20%。
Q08（站 8/8｜細胞凋亡內部步驟：膜包覆分裝）
 * ② 序列：還原 the cell cannot pinch off membrane-bound fragments；鎖=["cleaves typical executioner-caspase targets", "plasma membrane stays intact", "cannot pinch off membrane-bound fragments"]；def 讀法(): yield {"值": "B"}
 * ③ 增長 △：從「凋亡 vs. 壞死二選一」移一站到「凋亡內部細分步驟」，排除上游 caspase 啟動與破膜壞死，單獨鎖定中段膜包覆分裝。
 * ④ 樞紐 △▽：≙ 凋亡順序：caspase 活化並切割受質（已完成）→ 膜保持完整並切出膜包覆碎片（受阻）→ 吞噬細胞清除（尚未發生） → ∴ 受阻環節為凋亡分裝步驟 → B) packaging during apoptosis
 * ⑤ 對立 ⚑：
   * 錯 A = 條件：題幹已明言執行型 caspase 受質已被切割，代表上游起始活化已完成。
   * 錯 C = 對象：把壞死（necrosis）的破膜外漏錯套到凋亡上，違反 plasma membrane stays intact。
   * 錯 D = 方向：時序往後滑了一站，吞噬清除是碎片形成之後的下游步驟。
如果你接下來要把這份新卷 20261202-1000 的 Ch12（Q09 起）也照同樣的 ①–⑤ 契約拆開解，直接拍過來就行。
