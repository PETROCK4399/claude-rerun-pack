import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from typing import NewType, Literal
from 四支柱 import 題, 對照, 模組, 掃描, 界線點

# 普化：量綱是 NewType
Kelvin = NewType("Kelvin", float)
d = 6.23 / 1.12
機 = lambda q: round(d * 0.082057 * q.條件["T"] / q.條件["P"])
捷 = lambda q: round(d * 22.414)
z1 = 對照(題("Q53", "at STP", "求 M", {"T": Kelvin(273.15), "P": 1.0}),
          題("Q53′", "110°C", "求 M", {"T": Kelvin(383.15), "P": 1.0}), 機, 捷, "P/T == 1/273.15")
pts = 掃描(z1, "T", range(250, 401), lambda T: 題("_", "", "", {"T": Kelvin(T), "P": 1.0}))
print("普化", z1.A.正解, z1.B.正解, "界線 T =", 界線點(pts))

# 普生：量綱是有序類別
狀態 = Literal["卡在 GTP（關不掉）", "卡在 GDP（開不了）"]
機2 = lambda q: {"cannot hydrolyze GTP": "cAMP 持續高", "cannot exchange GDP": "cAMP 低"}[q.錨]
捷2 = lambda q: "cAMP 低"                       # 「G 蛋白壞了＝訊號沒了」
z2 = 對照(題("R2.Q04", "cannot exchange GDP", "cAMP 怎麼變"),
          題("LIFE.Q02", "cannot hydrolyze GTP", "cAMP 怎麼變"), 機2, 捷2, "壞在開側才成立")
軸 = ["cannot exchange GDP", "cannot hydrolyze GTP"]
print("普生", z2.A.正解, z2.B.正解, "界線 =", 界線點(掃描(z2, "壞在哪", 軸, lambda s: 題("_", s, ""))))

# 不合格的 zip 會被擋
try: 對照(題("X", "a", "讀"), 題("Y", "b", "別的讀法"), 機2, 捷2, "")
except AssertionError as e: print("擋下：", e)

# ── 用途二：回報 ──
from 四支柱 import 回報
r = 回報(側="界線外", 某人做="把燒瓶放回冰水浴再秤一次", 錯配的小麻煩="算出的分子量偏大，要重做一次", 真理那一半="接近 0°C 時乘 22.4 差不到 1%")
try: 回報(側="界線內", 某人做="連答鎖定 Q01＝超極化", 錯配的小麻煩="x", 真理那一半="y"); print("✗ 沒擋住")
except AssertionError as e: print("✓ 擋住：", e)
try: 回報(側="界線內", 某人做="□", 錯配的小麻煩="x", 真理那一半="y"); print("✗ 沒擋住")
except AssertionError as e: print("✓ 擋住：", e)
print("✓ 回報 合格：", r.某人做)
