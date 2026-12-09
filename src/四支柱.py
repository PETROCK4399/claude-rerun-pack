"""四支柱｜跨科共同程式（大一下各科 import 這一份）
a for-zip　b if-elif-andOnlyIf　c for x in 軸　d @dataclass
各科只另寫：量綱（單位或類別）、機制函式、捷徑函式。這份不放任何科目的內容。

━━ 給 AI：這份程式有兩個用途，同一份資料同時餵兩邊 ━━

用途一｜生成人類考卷
  人看到的永遠是正常考卷，不是這份程式。流程：
  1. AI 照使用者格式寫題（最小場景、引號題幹、@題Quiz、選項），存成 題／對照。
  2. 每組 zip 建成 對照(A, B, 機制, 捷徑, 界線)；__post_init__ 的五條 assert 先檢查：
     讀法相同、錨不同、換錨答案翻、捷徑在 A 答對、捷徑到 B 翻車。過不了就不准出卷。
  3. 再多檢查一條：捷徑給的答案要出現在 B 的選項裡，否則這題沒在考那條錯誤理論。
  4. 轉P2() 把 對照／題 轉成 P₂ JSON，交給 claude-rerun-pack 的 src/p2mc/p2mc.py 排成 2 頁試題卷。
  正解字母照實考作答串（Trace Aligned）排位，只印在答案串檔，不印在卷上。

用途二｜生產最小場景
  模組(名, 掛=對照, 場景) 是一組 zip 在現實裡的落點。場景只寫某人的處境，不寫機制與答案。
  子代理拿到一個 模組：讀 掛 的機制與捷徑，判斷現實量到的數或狀態落在 界線 的哪一邊，
  界線內捷徑可用、界線外照機制走。一個 模組＝一個對話。
  子代理必須交回一個 回報（四格都填，缺一格或寫成對答案就駁回）：
    側｜讀數落在界線內或界線外
    某人做｜某人接下來在現實裡做的一個具體動作（不准寫 Q 號、選項、「連答鎖定」）
    錯配的小麻煩｜照捷徑做會碰到的小麻煩；某人一定活下來
    真理那一半｜捷徑接近事實的那一半（它在界線內為什麼能用）
  只還原題目、機制、捷徑、界線＝用途一的驗收；交回 回報 才算用途二完成。
  掃描() 沿著軸把機制和捷徑都跑一遍：數字科畫成兩條線，類別科排成一列；
  兩者第一次一致的位置就是界線（界線點()）。zip 只是這條線上的兩個點。

所以：題目錯（五條 assert 不過）就不准印卷，也不准生場景；兩個用途共用同一道檢查。
"""
from dataclasses import dataclass, field
from typing import Any, Callable, Iterable, Literal, NewType
import re

# ── d｜形狀 ─────────────────────────────────────────────
@dataclass
class 題:
    號: str
    錨: str                      # 兩題唯一不同的那段字面
    讀法: str = ""               # 疑問片語；同組 zip 必相同（可交給 對照 統一寫一次）
    條件: dict = field(default_factory=dict)   # 帶量綱的變數，例 {"T": Kelvin(383.15)}
    正解: Any = None

@dataclass
class 對照:                        # 一組 zip；a 產出它
    A: 題
    B: 題
    機制: Callable[[題], Any]      # 真正的推理
    捷徑: Callable[[題], Any]      # 在 A 剛好答對、到 B 翻車的那條錯誤理論
    界線: str                      # 捷徑成立的範圍（文字即可，數字科可寫算式）
    讀法: str = ""                 # 兩題共用的疑問片語，只寫一次
    def __post_init__(self):       # 支柱二｜可否證：五條
        if self.讀法: self.A.讀法 = self.B.讀法 = self.讀法
        assert self.A.讀法 == self.B.讀法, "讀法要相同"
        assert self.A.錨 != self.B.錨, "錨要不同（只換一個變數）"
        a, b = self.機制(self.A), self.機制(self.B)
        assert a != b, "換了錨，答案要翻"
        assert self.捷徑(self.A) == a, "捷徑在 A 要剛好答對"
        assert self.捷徑(self.B) != b, "捷徑到 B 要翻車"
        self.A.正解, self.B.正解 = a, b

@dataclass
class 回報:                        # 用途二的出口：子代理交回這個，不是答案
    側: Literal["界線內", "界線外"]
    某人做: str
    錯配的小麻煩: str
    真理那一半: str
    def __post_init__(self):
        for k in ("某人做", "錯配的小麻煩", "真理那一半"):
            v = getattr(self, k)
            assert v and v != "□", f"{k} 要填"
            assert not re.search(r"Q\d|連答|選項|正解", v), f"{k} 要寫生活，不是對答案"

@dataclass
class 模組:                        # 最小場景框：只寫處境
    名: str
    掛: Any                        # 一組 對照，或同一區的幾組
    場景: str                      # 某人的處境；不寫機制、捷徑、答案
    讀數: str                      # 某人在現實裡看得到、會落在界線兩側的那個量或狀態
    交回: type = 回報
    def __post_init__(self):
        assert self.讀數, "沒有讀數，子代理無從判斷落在界線哪一側"
        zs = self.掛 if isinstance(self.掛, (tuple, list)) else (self.掛,)
        for z in zs:
            for q in (z.A, z.B):
                if q.正解 is not None:
                    assert str(q.正解) not in self.場景, "場景洩漏答案"

# ── c｜掃描：一張圖＝一次掃描；軸可以是數（range）也可以是有序類別（list）──
def 掃描(z: 對照, 變數: str, 軸: Iterable, 造題: Callable[[Any], 題]):
    點 = []
    for x in 軸:
        q = 造題(x)
        點.append((x, z.機制(q), z.捷徑(q)))
    return 點

def 界線點(點):
    """兩條線第一次相交（數字科）或第一次一致（類別科）的位置。"""
    for x, m, s in 點:
        if m == s: return x
    return None

# ── b｜真理：T 句寫成查核（上限 3 次＋待查）─────────────────
def ifAndOnlyIf(區號, 契約, 上限=3):
    def 裝飾(題組):
        def wrapper():
            g, 值 = 題組(), None
            while True:
                try: 訊號 = g.send(值)
                except StopIteration: return
                要點 = 契約(訊號)
                值 = yield 訊號
                for _ in range(上限):
                    if 值 == 要點: break
                    值 = yield ("駁回", 訊號, 要點)
                else: 值 = (訊號, "待查")
        return wrapper
    return 裝飾

# ── 用途一的出口：對照／題 轉成 P₂ JSON（p2mc.py 排版）────────────────
def 轉P2(標題, 區們, 單題=(), 全卷=None, 前卷=None):
    """區們＝[(區號, 區名, [對照…], 圖或None)]；單題＝[(區號, 題)]。
    每個 題.條件 要有：題幹核、場景、IDEA、選、答（字母）；回傳可直接 json.dump 的 dict。"""
    items, zones = [], []
    def 收(q):
        c = q.條件
        items.append({"n": int(q.號), "母": c.get("母", f"P₁ Q{int(q.號):02d}"), "讀": q.讀法, "錨": [q.錨],
                      "題": f"{c['場景']} {c['核']} {q.讀法} 作答：___。", "核": c["核"], "場景": c["場景"],
                      "IDEA": c["IDEA"], "選": c["選"], "答": c["答"], **({"承": c["承"]} if "承" in c else {})})
    for 區號, 區名, 對照們, 圖 in 區們:
        qs, zp = [], []
        for z in 對照們:
            收(z.A); 收(z.B); qs += [int(z.A.號), int(z.B.號)]
            zp.append([int(z.A.號), int(z.B.號), {"捷徑": z.捷徑.__doc__ or "", "界線": z.界線}])
        for 區, q in 單題:
            if 區 == 區號: 收(q); qs.append(int(q.號))
        zones.append({"id": 區號, "名": 區名, "qs": qs, "zip": zp, "圖": 圖})
    p = {"title": 標題, "sub": "", "zones": zones, "items": sorted(items, key=lambda x: x["n"])}
    if 全卷: p["全卷"] = 全卷
    if 前卷: p["前卷"] = 前卷
    return p
