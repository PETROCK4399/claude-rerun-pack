# 普化 Ch6｜TSn 母版資料（Zumdahl 6 LIFE，α01–α34；α01–α26 的正解依同一條實考作答串）
TRACE = "CEBDACCDDD" "AABDDBACBC" "CBACAC"
RING = ["對象", "方向", "層級", "條件", "必要", "手誤"]
NAME = "TSn 母版（LIFE α01–α34：選擇 26＋簡答 8）"
TAG = "TSn"
PFX = "α"

def a(n): return f"α{n:02d}"

ZONES = [
 dict(id="I", ids=[a(i) for i in range(1, 6)], 鏈=["ΔE = q + w；剛性容器 w = 0", "Eₖ = ½mv²；km/h 換成 m/s", "系統對外做功 w < 0", "w = −P_ext·ΔV；1 L·atm = 101.3 J", "ΔV = |w| ÷ P_ext；ΔV ≠ V"],
      圖="P–V 圖：|w| = P_ext·ΔV 是矩形面積；只知面積，不知 V 從哪裡開始",
      zip=[(a(4), a(5), "已知 ΔV 求 w ↔ 已知 w 求 ΔV")], 謎團="α01 再移一站：容器可剛可柔時，ΔE 為什麼定不下來？要知道路徑，題幹只給 q"),
 dict(id="II", ids=[a(i) for i in range(6, 11)], 鏈=["w = −P_ext·ΔV；P_ext = 0 ∴ w = 0", "ΔH − ΔE = Δn(g)·RT", "C = n·C_m；Σq = 0", "q(金屬) = −q(水)", "N ≥ q ÷ ΔH_fus，取上整數"],
      圖="能量帳：熱從高溫物體流到低溫物體，兩邊 q 等量反號",
      zip=[(a(8), a(9), "知 C_m 求末溫 ↔ 不知 ΔT 只能報 q")], 謎團="α09 再移一站：只知 q(metal)、不知 ΔT，能不能認出是哪種金屬？資料不足，算不出來"),
 dict(id="III", ids=[a(i) for i in range(11, 16)], 鏈=["Σm·c·(T − Tᵢ) = 0", "先比 q 與 m·c·(100 − Tᵢ)", "q = (C水 + C殼)·ΔT ÷ m", "ΔE = q + w；換成每 mol", "C = q ÷ ΔT；同一量熱計 C 不變"],
      圖="溫度槓桿：末溫落在兩端之間，靠近 m·c 大的一端",
      zip=[(a(13), a(15), "殼與水分開算 ↔ 整個量熱計一個 C")], 謎團=""),
 dict(id="IV", ids=[a(i) for i in range(16, 20)], 鏈=["q(金屬) = −[q(水) + q(杯)]", "q = ξ·ΔH；ξ = n ÷ 係數", "n = PV ÷ RT；Q = n × 891", "q(surr) = −q(sys)"],
      圖="定壓下的熱帳：系統吸多少，外界就付多少",
      zip=[(a(17), a(18), "由質量求 n ↔ 由 PV 求 n")], 謎團="α18 再移一站：真實甲烷在高壓罐裡偏離理想氣體，n 要怎麼修正？要用 Ch5 的 van der Waals，Ch6 推不出"),
 dict(id="V", ids=[a(i) for i in range(20, 25)], 鏈=["ξ = min(nᵢ ÷ 係數ᵢ)", "ξ = q ÷ ΔH；n(Na) = 2ξ", "ξ = q ÷ ΔH；n(Fe₂O₃) = 2ξ", "同 T、V：n ∝ P；Q = n·M·(kJ/g)", "反轉變號，乘倍同乘"],
      圖="反應進度 ξ：q = ξ·ΔH，每個物種 n = 係數 × ξ",
      zip=[(a(21), a(22), "由 q 求反應物 ↔ 由 q 求產物")], 謎團=""),
 dict(id="VI", ids=[a(25), a(26)], 鏈=["依目標式定每式的方向與倍數", "反轉式 1 ＋ 兩倍式 2"],
      圖="赫斯迴路：同起同終，ΔH 相等",
      zip=[(a(25), a(26), "字母式 ↔ 真實物種")], 謎團=""),
 dict(id="VII", ids=[a(i) for i in range(27, 35)], 鏈=["Σ(倍數 × ΔHᵢ)", "q = ξ·ΔH；ξ = n(M₂O₃)", "ΔH = Σ燃燒(反) − Σ燃燒(產)", "ΔH ≈ Σ拆鍵 − Σ成鍵；看 Br₂ 狀態", "ΔH° = ΣνΔH°f(產) − ΣνΔH°f(反)", "標準態元素 ΔH°f = 0", "由 ΔH° 解出未知的 ΔH°f", "E_el = η·n·ΔH；t = E ÷ P"],
      圖="生成焓階梯：元素在 0，ΔH° = 產物那一階 − 反應物那一階",
      zip=[(a(29), a(31), "燃燒熱湊目標 ↔ 生成焓解未知"), (a(30), a(32), "Br₂(g) 不加汽化熱 ↔ Br₂(l) 生成焓是 0")],
      謎團="α30 再移一站：平均鍵能估出的 ΔH 為什麼和生成焓算的不同？平均鍵能本身就是近似，Ch6 只能估"),
]

def mc(n, 讀, 題, 選, 鎖, 誘, 旗, 由, 站, 式, 單位, 規, P2):
    return dict(n=a(n), slot=n, 讀=讀, 題=題, 選=選, 鎖=鎖, 誘=誘, 旗=旗, 由=由, 站=站, 式=式, 單位=單位, 規=規, P2=P2)

Q = [
 mc(1, "容器可剛可柔，哪一個量還確定得了？", "A gas {absorbs 45.0 J} of heat. Its container {may be rigid or flexible}. Which quantity can be determined?",
    ["ΔE = −45.0 J", "w = 0", "q = +45.0 J", "ΔE = +45.0 J", "q = −45.0 J"], ["absorbs 45.0 J", "may be rigid or flexible"],
    "D", "條件", "認定容器一定剛性 ∴ w = 0", 1, "45.0", "J", "吸熱 q > 0；w 隨容器而定", "改成剛性容器：ΔE = +45.0 J"),
 mc(2, "108 km/h 換成 m/s 是多少？", "A {1.80 kg} cart moves at {108 km/h}. What is its kinetic energy?",
    ["10.5 kJ", "2.92 kJ", "1.62 kJ", "810 kJ", "0.810 kJ"], ["1.80 kg", "108 km/h"],
    "A", "層級", "km/h 沒換成 m/s", 2, "0.5 * 1.80 * (108 / 3.6)**2 / 1000", "kJ", "Eₖ = ½mv²", "倒過來：動能 0.810 kJ 時速度是多少？30.0 m/s"),
 mc(3, "吸熱 q、對外做功 W，內能什麼時候增加？", "A system {absorbs heat q} and {does work of magnitude W} on its surroundings. When does its internal energy increase?",
    ["q < W", "q > W", "q = W", "q = 0", "Any q > 0"], ["absorbs heat q", "does work of magnitude W"],
    "A", "方向", "把 ΔE = q − W 的不等號寫反", 3, None, None, "ΔE = q − W > 0 ∴ q > W", "改成外界對系統做功 W：任何 q > −W"),
 mc(4, "問的是到達外界的功，要報正值還是帶號的 w？", "A gas expands from 3.00 L to 7.50 L against a {fixed 2.00 atm}. How much energy {reaches the surroundings as work}?",
    ["−912 J", "9.00 J", "1.52 × 10³ J", "912 J", "4.50 J"], ["fixed 2.00 atm", "reaches the surroundings as work"],
    "A", "對象", "報了系統的 w，不是外界收到的功", 4, "2.00 * (7.50 - 3.00) * 101.3", "J", "外界收到 |w| = P_ext·ΔV", "改問系統的 w：−912 J"),
 mc(5, "末體積不知道，能求的是 ΔV 還是 V？", "A gas does {1.20 kJ of expansion work} against 745 torr. The {final volume is unknown}. Which value can be found?",
    ["ΔV = +12.1 L", "Vᵢ = 12.1 L", "V_f = 12.1 L", "ΔV = −12.1 L", "ΔV = +0.0159 L"], ["1.20 kJ of expansion work", "final volume is unknown"],
    "C", "對象", "把 ΔV 當成末體積", 5, "1200 / 101.3 / (745 / 760)", "L", "ΔV = |w| ÷ P_ext", "再給初體積 0.310 L：V_f = 12.4 L"),

 mc(6, "兩次膨脹的外壓各是多少？", "A gas expands by 27.5 L in each of two trials. Trial I pushes against a {constant 3.20 atm}. Trial II expands {into a vacuum}. What are (w_I, w_II), in L·atm, for the gas?",
    ["(+88.0, 0)", "(−88.0, −88.0)", "(−88.0, 0)", "(0, −88.0)", "(−8.91 × 10³, 0)"], ["constant 3.20 atm", "into a vacuum"],
    "A", "方向", "膨脹功記成正", 1, "-3.20 * 27.5", "L·atm", "w = −P_ext·ΔV；真空 P_ext = 0", "Trial I 改成壓縮 27.5 L：(+88.0, 0)"),
 mc(7, "只數氣體，Δn(g) 是多少？", "Estimate ΔH − ΔE at 298 K ({neglect liquid volume}). {CO(g) + 3H₂(g) → CH₄(g) + H₂O(l)}",
    ["+7.43 kJ", "−4.96 kJ", "−7.43 kJ", "0 kJ", "−2.48 kJ"], ["neglect liquid volume", "CO(g) + 3H₂(g) → CH₄(g) + H₂O(l)"],
    "B", "對象", "把 H₂O(l) 也數成氣體，Δn = −2", 2, "(1 - 4) * 8.314 * 298 / 1000", "kJ", "ΔH − ΔE = Δn(g)·RT", "水改成 H₂O(g)：Δn = −2，−4.96 kJ"),
 mc(8, "銅給的是莫耳熱容量，要先換成什麼？", "25.0 g of Cu at 80.0 °C is added to 50.0 g of water at 20.0 °C. For Cu, M = 63.55 g/mol and the {molar heat capacity is 24.44 J/(mol·K)}. What is the {final temperature}?",
    ["64.7 °C", "20.0 °C", "26.3 °C", "22.6 °C", "40.0 °C"], ["molar heat capacity is 24.44 J/(mol·K)", "final temperature"],
    "A", "對象", "把莫耳熱容量當成比熱", 3, "(25.0/63.55*24.44*80.0 + 50.0*4.18*20.0) / (25.0/63.55*24.44 + 50.0*4.18)", "°C", "C(Cu) = n·C_m；Σq = 0", "給末溫求銅的質量"),
 mc(9, "金屬的 ΔT 不知道，還能確定什麼？", "All the heat a metal loses warms {80.0 g of water by 5.00 °C}. The {metal's ΔT is unknown}. Which result follows?",
    ["q(metal) = +1.67 kJ", "c(metal) = 0.382 J/(g·K)", "PV = nRT gives q(metal)", "q(metal) = −1.67 kJ", "q(metal) is undetermined"], ["80.0 g of water by 5.00 °C", "metal's ΔT is unknown"],
    "C", "對象", "拿氣體定律解量熱", 4, "-80.0 * 4.18 * 5.00 / 1000", "kJ", "q(metal) = −q(水)", "再給金屬 ΔT 與質量：可求 c(metal)"),
 mc(10, "13.02 顆夠不夠？要怎麼取整？", "Each ice cube at 0 °C {absorbs 6.02 kJ} if it melts completely. What is the {minimum number of whole cubes} needed to cool 750.0 g of water from 25.0 °C to 0 °C?",
    ["13", "1", "75", "14", "130"], ["absorbs 6.02 kJ", "minimum number of whole cubes"],
    "A", "方向", "13.02 往下取整", 5, None, None, "N = 750.0 × 4.18 × 25.0 ÷ 6020 = 13.02 ∴ 取上整數 14", "改成冷卻到 10.0 °C：9 顆"),

 mc(11, "兩種液體各自的 m·c 是多少？", "Mix {40.0 g of liquid at 288 K (c = 3.00 J/(g·K))} with {60.0 g of another at 338 K (c = 1.00 J/(g·K))}. What is the final temperature?",
    ["305 K", "318 K", "313 K", "301 K", "321 K"], ["40.0 g of liquid at 288 K (c = 3.00 J/(g·K))", "60.0 g of another at 338 K (c = 1.00 J/(g·K))"],
    "C", "對象", "直接平均兩個溫度", 1, "(40.0*3.00*288 + 60.0*1.00*338) / (40.0*3.00 + 60.0*1.00)", "K", "Σm·c·(T − Tᵢ) = 0", "兩種 c 對調：321 K"),
 mc(12, "10.0 kJ 夠不夠把水加熱到 100 °C？", "A {50.0 g sample of water at 30.0 °C} {absorbs 10.0 kJ} at 1 atm. What are its final temperature and phase?",
    ["77.8 °C, liquid", "47.8 °C, liquid", "100 °C, all vapor", "100 °C, partly vaporized", "100 °C, liquid"], ["50.0 g sample of water at 30.0 °C", "absorbs 10.0 kJ"],
    "D", "條件", "沒先比 q 與到 100 °C 所需的熱", 2, "30.0 + 10.0e3 / (50.0 * 4.18)", "°C", "先比 10.0 kJ 與 m·c·(100 − 30) = 14.6 kJ", "改成吸 20.0 kJ：100 °C，部分汽化"),
 mc(13, "殼和水各吸多少熱？要不要除以 6.00 g？", "A {0.500 kg calorimeter shell has c = 0.500 kJ/(kg·K)} and contains 1.50 kg of water. Burning {6.00 g of sample} warms both by 4.00 K. How much heat is released per gram?",
    ["26.1 kJ/g", "4.35 kJ/g", "4.18 kJ/g", "4.51 kJ/g", "0.167 kJ/g"], ["0.500 kg calorimeter shell has c = 0.500 kJ/(kg·K)", "6.00 g of sample"],
    "A", "必要", "沒除以 6.00 g", 3, "(1.50 * 4.18 + 0.500 * 0.500) * 4.00 / 6.00", "kJ/g", "q = (C水 + C殼)·ΔT ÷ m", "漏了殼：4.18 kJ/g"),
 mc(14, "放熱和對外做功各帶什麼號？再除以幾 mol？", "In a piston calorimeter, burning {0.150 g of C₂H₆} releases 7.88 kJ as heat and {does 0.50 kJ of work} on the surroundings. What is ΔE per mole of C₂H₆ (M = 30.07 g/mol)?",
    ["+1.68 × 10³ kJ/mol", "−1.58 × 10³ kJ/mol", "−1.48 × 10³ kJ/mol", "−1.68 × 10³ kJ/mol", "−8.38 kJ/mol"], ["0.150 g of C₂H₆", "does 0.50 kJ of work"],
    "C", "方向", "對外做功記成 +0.50", 4, "(-7.88 - 0.50) / (0.150 / 30.07)", "kJ/mol", "ΔE = q + w；除以 n", "改問 ΔH（定壓 q）：−1.58 × 10³ kJ/mol"),
 mc(15, "同一個量熱計，C 會變嗎？", "Burning 1.85 g of benzoic acid (26.42 kJ/g released) raises a calorimeter's temperature by {4.71 K}. Burning another sample {in the same calorimeter} raises it by 3.20 K. How much heat does the second sample release?",
    ["48.9 kJ", "10.4 kJ", "84.5 kJ", "33.2 kJ", "3.24 kJ"], ["4.71 K", "in the same calorimeter"],
    "A", "必要", "只算了第一個樣品", 5, "1.85 * 26.42 / 4.71 * 3.20", "kJ", "C = q ÷ ΔT；C 不變", "改問量熱計 C：10.4 kJ/K"),

 mc(16, "金屬放的熱分給了哪兩個對象？", "A metal (42.0 g, 88.00 °C) is added to water (60.0 g, 20.00 °C) {in a cup (95.0 J/K, initially 22.00 °C)}. All three {reach 26.50 °C} with no heat loss. What is the metal's specific heat, in J/(g·K)?",
    ["0.631", "0.797", "0.870", "0.602", "0.166"], ["in a cup (95.0 J/K, initially 22.00 °C)", "reach 26.50 °C"],
    "A", "必要", "漏了杯子吸的熱", 1, "(60.0*4.18*(26.50-20.00) + 95.0*(26.50-22.00)) / (42.0*(88.00-26.50))", "", "q(金屬) = −[q(水) + q(杯)]", "杯子與水同溫 20.00 °C 起"),
 mc(17, "12.0 g 甲醇是幾 mol？方程式係數是 2 嗎？", "At constant pressure, {12.0 g of CH₃OH} (M = 32.04 g/mol) burns completely. What is q for the reaction? {2CH₃OH(l)} + 3O₂(g) → 2CO₂(g) + 4H₂O(l) ΔH = −1452 kJ",
    ["−272 kJ", "−544 kJ", "−726 kJ", "−136 kJ", "+272 kJ"], ["12.0 g of CH₃OH", "2CH₃OH(l)"],
    "B", "層級", "沒除以係數 2", 2, "12.0 / 32.04 / 2 * (-1452)", "kJ", "q = ξ·ΔH；ξ = n ÷ 2", "倒過來：放 726 kJ 要燒幾克？32.0 g"),
 mc(18, "兩罐的 n 各用哪個溫度算？", "Two CH₄ tanks each hold 5.00 × 10⁴ L at 1.00 atm. {Tank I is at 25.0 °C} and {tank II at 0.0 °C}. Burning CH₄ releases 891 kJ/mol. Find the heat released by each sample (I, II), in 10⁶ kJ.",
    ["(1.99, 1.99)", "(1.99, 1.82)", "(1.82, 1.99)", "(1.82, 1.82)", "(0.00204, 0.00223)"], ["Tank I is at 25.0 °C", "tank II at 0.0 °C"],
    "B", "對象", "兩罐溫度對調", 3, "5.00e4 / (0.08206 * 298.15) * 891 / 1e6", "", "n = PV ÷ RT；Q = n × 891", "兩罐都改 1.50 atm：(2.73, 2.98)"),
 mc(19, "反應吸熱，外界的 q 帶什麼號？", "At constant pressure, {2.50 mol of CaCO₃} decomposes with ΔH = +178 kJ per mole of CaCO₃. What is {q for the surroundings}?",
    ["+4.45 × 10⁵ J", "−4.45 × 10⁵ J", "−445 J", "−1.78 × 10⁵ J", "+445 J"], ["2.50 mol of CaCO₃", "q for the surroundings"],
    "A", "方向", "沒換成外界的號", 4, "-2.50 * 178 * 1000", "J", "q(surr) = −q(sys)", "改問系統的 q：+4.45 × 10⁵ J"),

 mc(20, "哪一個是限量試劑？", "At constant pressure, mix {30.0 mL of 0.250 M NaOH} and {20.0 mL of 0.150 M H₂SO₄}. Find q for the completed reaction. H₂SO₄ + 2NaOH → Na₂SO₄ + 2H₂O ΔH = −114 kJ",
    ["−0.428 kJ", "−0.855 kJ", "−0.342 kJ", "−0.171 kJ", "+0.342 kJ"], ["30.0 mL of 0.250 M NaOH", "20.0 mL of 0.150 M H₂SO₄"],
    "A", "必要", "沒比較限量，直接用 NaOH", 1, "min(30.0*0.250/2, 20.0*0.150) / 1000 * (-114)", "kJ", "ξ = min(nᵢ ÷ 係數ᵢ)", "NaOH 改成 0.150 M：−0.257 kJ"),
 mc(21, "ξ 是多少？Na 是幾倍的 ξ？", "Na reacts with excess Cl₂, {releasing 41.1 kJ} at constant pressure. Find the mass of Na consumed (M = 22.99 g/mol). {2Na(s)} + Cl₂(g) → 2NaCl(s) ΔH = −822 kJ",
    ["1.15 g", "4.60 g", "2.30 g", "0.100 g", "0.0500 g"], ["releasing 41.1 kJ", "2Na(s)"],
    "B", "層級", "n(Na) 多乘了一次 2", 2, "41.1 / 822 * 2 * 22.99", "g", "ξ = q ÷ ΔH；n(Na) = 2ξ", "改問 NaCl 的質量：5.84 g"),
 mc(22, "ξ 換成 Fe₂O₃ 要乘幾？", "Oxidizing iron {releases 206 kJ} at constant pressure. What mass of Fe₂O₃ forms (M = 159.69 g/mol)? 4Fe(s) + 3O₂(g) → {2Fe₂O₃(s)} ΔH = −1648 kJ",
    ["20.0 g", "39.9 g", "79.8 g", "0.250 g", "1.57 × 10⁻³ g"], ["releases 206 kJ", "2Fe₂O₃(s)"],
    "C", "對象", "用了 Fe 的係數 4", 3, "206 / 1648 * 2 * 159.69", "g", "n(Fe₂O₃) = 2ξ", "改問消耗的 Fe：27.9 g"),
 mc(23, "同 T、同 V，兩罐的 n 比是多少？", "Two tanks at {equal volume and temperature} contain ideal gases. Propane: {2.00 atm}, 50.3 kJ/g, 44.10 g/mol. Methane: 1.00 atm, 55.5 kJ/g, 16.04 g/mol. Find the ratio of heat released, propane to methane.",
    ["4.98", "2.49", "2.00", "1.81", "0.201"], ["equal volume and temperature", "2.00 atm"],
    "B", "必要", "漏了壓力比 2", 4, "2.00 * 44.10 * 50.3 / (1.00 * 16.04 * 55.5)", "", "n ∝ P；Q = n·M·(kJ/g)", "兩罐同壓：2.49"),
 mc(24, "目標式是給定總和的反轉幾倍？", "Find ΔH for {2E + 4F → 4A + 2B} using: 2A + B → C, −40 kJ; C → D + E, +25 kJ; D → 2F, −15 kJ.",
    ["−60 kJ", "+30 kJ", "+60 kJ", "−30 kJ", "+80 kJ"], ["2E + 4F → 4A + 2B"],
    "D", "方向", "沒反轉也沒乘 2", 5, "-2 * (-40 + 25 - 15)", "kJ", "三式相加後反轉乘 2", "目標改成 E + 2F → 2A + B：+30 kJ"),

 mc(25, "V 在哪一式？每式要反轉嗎？", "Find ΔH for {V → X + 2Z} using: X → 2Y, +80 kJ; W → Y + Z, +45 kJ; 2W → V, −30 kJ.",
    ["+40 kJ", "−40 kJ", "−140 kJ", "−5 kJ", "+200 kJ"], ["V → X + 2Z"],
    "B", "方向", "整個目標方向給反", 1, "30 + 2*45 - 80", "kJ", "反轉式3 ＋ 兩倍式2 ＋ 反轉式1", "目標改成 X + 2Z → V：−40 kJ"),
 mc(26, "NO₂ 那一式要乘幾倍？", "Find ΔH for {2NO(g) + O₂(g) → 2NO₂(g)}. N₂(g) + O₂(g) → 2NO(g), +181 kJ; ½N₂(g) + O₂(g) → NO₂(g), +32.5 kJ.",
    ["+65.0 kJ", "−148.5 kJ", "−116 kJ", "+116 kJ", "+246 kJ"], ["2NO(g) + O₂(g) → 2NO₂(g)"],
    "B", "層級", "式 2 沒乘 2", 2, "2*32.5 - 181", "kJ", "反轉式1 ＋ 兩倍式2", "目標改成 NO₂ 分解成 NO：+58.0 kJ／mol NO₂"),
]

def sr(n, 讀, 題, 鎖, 站, 式, 單位, 規, 答, 旗, 由, P2):
    return dict(n=a(n), 讀=讀, 題=題, 鎖=鎖, 站=站, 式=式, 單位=單位, 規=規, 答=答, 旗=旗, 由=由, P2=P2)

PART2 = [
 sr(27, "四式各乘幾倍，才湊出目標？", "Find ΔH for {A + B + 2E → 2G}: A + B → C, −120 kJ; C → 2D, +45 kJ; 2D + 2E → 2F, −60 kJ; {F → G, +10 kJ}.",
    ["A + B + 2E → 2G", "F → G, +10 kJ"], 1, "-120 + 45 - 60 + 2*10", "kJ", "式1 + 式2 + 式3 + 2 × 式4", "−115 kJ",
    "層級", "式4 已是兩倍又乘一次 ∴ −95 kJ", "目標改成 G 分解回 A、B、E：+115 kJ"),
 sr(28, "M₂O₃ 的生成式怎麼湊？最後要乘幾 mol？", "What is q at constant pressure when {0.500 mol of M₂O₃(s)} forms from M(s) and O₂(g)? 2M + 6HCl → 2MCl₃ + 3H₂, −1052 kJ; M₂O₃ + 6HCl → 2MCl₃ + 3H₂O(l), −218 kJ; {H₂ + ½O₂ → H₂O(l), −286 kJ}.",
    ["0.500 mol of M₂O₃(s)", "H₂ + ½O₂ → H₂O(l), −286 kJ"], 2, "0.500 * (-1052 + 218 + 3*(-286))", "kJ", "式1 − 式2 + 3 × 式3，再乘 ξ", "−846 kJ",
    "必要", "沒乘 0.500 mol ∴ −1692 kJ", "改成 1.25 mol：−2115 kJ"),
 sr(29, "三個燃燒熱要怎麼加減，才湊出目標式？", "Complete combustion of 1 mol of C₂H₄(g), H₂(g), or C₂H₆(g) {releases 1411, 286, or 1560 kJ}. What is ΔH for {C₂H₄(g) + H₂(g) → C₂H₆(g)}?",
    ["releases 1411, 286, or 1560 kJ", "C₂H₄(g) + H₂(g) → C₂H₆(g)"], 3, "-1411 - 286 + 1560", "kJ", "ΔH = Σ燃燒(反) − Σ燃燒(產)", "−137 kJ",
    "方向", "燃燒熱漏了負號 ∴ +137 kJ", "目標改成乙烷脫氫：+137 kJ"),
 sr(30, "Br₂ 已經是氣體，要不要加汽化熱？", "Estimate ΔH for {½H₂(g) + ½Br₂(g) → HBr(g)}. Bond enthalpies H–H, Br–Br, H–Br: 436, 193, 366 kJ/mol. {Vaporizing liquid Br₂ requires 30.9 kJ/mol}.",
    ["½H₂(g) + ½Br₂(g) → HBr(g)", "Vaporizing liquid Br₂ requires 30.9 kJ/mol"], 4, "0.5*436 + 0.5*193 - 366", "kJ", "Σ拆鍵 − Σ成鍵；Br₂(g) 不加汽化熱", "−51.5 kJ",
    "條件", "Br₂ 已是氣體仍加 ½ × 30.9 ∴ −36.1 kJ", "Br₂ 改成液體：−36.1 kJ"),
 sr(31, "燃燒生成的是 H₂O(g) 還是 H₂O(l)？", "Combustion of 1.00 mol of C₂H₅OH(l) to CO₂(g) and {H₂O(g)} has ΔH° = −1235 kJ. ΔH°f: CO₂(g) −393.5, {H₂O(g) −241.8}, H₂O(l) −285.8 kJ/mol. Find ΔH°f for C₂H₅OH(l).",
    ["H₂O(g)", "H₂O(g) −241.8"], 5, "2*(-393.5) + 3*(-241.8) - (-1235)", "kJ/mol", "ΔH° = 產 − 反；用 H₂O(g) 的值", "−277.4 kJ/mol",
    "對象", "用了 H₂O(l) 的 −285.8 ∴ −409.4 kJ/mol", "產物改成 H₂O(l)，ΔH° = −1367 kJ：−277.4 kJ/mol"),
 sr(32, "Br₂(l) 的生成焓是多少？", "ΔH°f for NaBr(s) is −361.1 kJ/mol and for {Br₂(g) is +30.9 kJ/mol}. Find ΔH°f for NaCl(s): Cl₂(g) + 2NaBr(s) → 2NaCl(s) + {Br₂(l)}, ΔH = −100.2 kJ.",
    ["Br₂(g) is +30.9 kJ/mol", "Br₂(l)"], 6, "(-100.2 + 2*(-361.1)) / 2", "kJ/mol", "Br₂(l) 是標準態 ∴ ΔH°f = 0", "−411.2 kJ/mol",
    "條件", "Br₂(l) 也用了 +30.9 ∴ −426.7 kJ/mol", "產物改成 Br₂(g)：ΔH 變為 −69.3 kJ"),
 sr(33, "移項後 3x 要除以幾？", "ΔH°f of Fe₂O₃(s) and CO₂(g) are −824.2 and −393.5 kJ/mol. Find ΔH°f for CO(g): Fe₂O₃(s) + {3CO(g)} → 2Fe(s) + 3CO₂(g), {ΔH = −24.8 kJ}.",
    ["3CO(g)", "ΔH = −24.8 kJ"], 7, "(3*(-393.5) - (-824.2) + 24.8) / 3", "kJ/mol", "3x = 3(−393.5) + 824.2 + 24.8", "−110.5 kJ/mol",
    "層級", "忘了除以 3 ∴ −331.5 kJ/mol", "改求 Fe₂O₃ 的 ΔH°f（給 CO 的值）：−824.2 kJ/mol"),
 sr(34, "燒出的能量只有幾成變成電？", "A generator burns {20.0 L of CH₄ at STP} (22.4 L/mol), releasing 891 kJ/mol. It delivers {40.0% of this energy} as electricity to a 40.0 W lamp. How many minutes can the lamp run?",
    ["20.0 L of CH₄ at STP", "40.0% of this energy"], 8, "20.0 / 22.4 * 891e3 * 0.400 / 40.0 / 60", "min", "E_el = η·n·ΔH；t = E ÷ P", "133 min",
    "對象", "漏乘效率 40.0% ∴ 331 min", "改成 60.0 W 燈：88.4 min"),
]

FIGMAP = {"I": "III", "II": None, "III": "VI", "IV": "I", "V": None, "VI": None, "VII": "IV"}
