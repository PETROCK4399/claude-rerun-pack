"""記帳.py — 刷完一區，一格只打 2～3 個字，自動補齊作答表.csv 的 11 欄。

用法
  python 記帳.py z04                 我自己刷：逐格輸入
  python 記帳.py z04 -j Claude -p    貼上 AI 的回覆，自動解析（Ctrl-D 結束；Colab 輸入空行結束）
選項
  -j 判斷者（預設 我）  -m 提取方式（預設 落筆，或 畫面）  -v 界線版（預設讀 界線版.json，沒有就是 1）

逐格輸入：側 對錯 [錯型]
  i＝內側 o＝外側｜1＝對 0＝錯｜錯了才加 t＝對象 h＝手誤      例：i1　o0t　o0h
  直接按 Enter＝跳過這格（覆蓋 會照實變低，不要補假資料）

給 AI 的固定格式（每格一行，貼回來就能解析）：
  格｜側｜對錯｜錯型      例：He⁺｜外側｜錯｜對象
"""
import csv, datetime, json, os, re, sys, argparse

對照表 = {
    "z01": ("Q03+Q11", ["問 λ 最長", "問 ν 最高", "問 E 最大"]),
    "z02": ("Q09+Q119", ["每個光子", "每 mol"]),
    "z03": ("Q14+Q19", ["電子繞射", "光電效應", "只有一種性質"]),
    "z04": ("Q23+Q24", ["H", "He⁺", "Li²⁺"]),
    "z05": ("Q34+Q26", ["n = ∞", "n = 5", "n = 2"]),
    "z06": ("Q46+Q126", ["1s", "2p", "3s", "3d"]),
    "z08": ("Q43+Q55", ["l = 0", "l = 1", "l = 2", "l = 3"]),
    "z07": ("Q48+Q49", ["3s", "3p", "3d", "3f"]),
    "z09": ("Q52+Q54", ["mₗ 超出", "l 是負的", "l ≥ n", "mₛ 不是 ±½"]),
    "z10": ("Q61+Q80", ["p¹", "p²", "p³", "p⁴", "p⁵"]),
    "z11": ("Q64+Q89", ["Sn", "Cr", "Cu", "Ag"]),
    "z12": ("Q90+Q81", ["Cu", "Zn", "Ca", "Ba"]),
    "z13": ("Q99+Q100", ["Be 到 B", "N 到 O", "P 到 S", "F 到 Ne"]),
    "z14": ("Q101+Q150", ["Mg⁺ 對 Al⁺", "Na⁺ 對 Mg⁺"]),
    "z15": ("Q145+Q153", ["原子對原子", "原子對陽離子", "原子對陰離子"]),
    "z16": ("Q113+Q169", ["Mg⁺ 和 Mg²⁺", "X 和 X⁻", "X 和 X⁺"]),
}

欄位 = ["日期", "題號", "對照", "界線版", "格", "側", "選項",
        "對錯", "錯型", "判斷者", "提取方式"]
檔 = "作答表.csv"


def 讀版(z):
    if os.path.exists("界線版.json"):
        return json.load(open("界線版.json", encoding="utf-8")).get(z, 1)
    return 1


def 逐格(軸):
    碼 = {"i": "內側", "o": "外側", "t": "對象", "h": "手誤"}
    for 格 in 軸:
        while True:
            s = input(f"{格}> ").strip().lower().replace(" ", "")
            if s == "":
                break                                    # 跳過
            m = re.fullmatch(r"([io])([01])([th]?)", s)
            if m and (m[2] == "1") == (m[3] == ""):      # 錯了才有錯型
                yield 格, 碼[m[1]], m[2] == "1", 碼.get(m[3], "")
                break
            print("  格式：i1／o0t／o0h，Enter 跳過")


def 解析(文字, 軸):
    for 行 in 文字.splitlines():
        欄 = [x.strip() for x in re.split(r"[｜|]", 行)]
        if len(欄) < 3 or 欄[0] not in 軸:
            continue                                     # 不在軸上的行一律丟掉
        側 = "內側" if "內" in 欄[1] else "外側" if "外" in 欄[1] else None
        對 = 欄[2] in ("對", "TRUE", "True", "1")
        錯型 = "" if 對 else ("對象" if len(欄) > 3 and "對象" in 欄[3]
                            else "手誤" if len(欄) > 3 and "手誤" in 欄[3] else "")
        if 側 and (對 or 錯型):
            yield 欄[0], 側, 對, 錯型
        else:
            print(f"  丟掉：{行}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("對照"); ap.add_argument("-j", default="我")
    ap.add_argument("-m", default="落筆"); ap.add_argument("-v", type=int)
    ap.add_argument("-p", action="store_true")
    a = ap.parse_args()
    題號, 軸 = 對照表[a.對照]
    版 = a.v or 讀版(a.對照)
    print(f"{a.對照}｜{題號}｜界線版 {版}｜判斷者 {a.j}｜軸：{'、'.join(軸)}")
    if a.p:
        print("貼上 AI 回覆，結束後 Ctrl-D（Colab：空行）")
        行們 = []
        try:
            while True:
                行 = input()
                if 行 == "" and "ipykernel" in sys.modules:
                    break
                行們.append(行)
        except EOFError:
            pass
        紀錄 = list(解析("\n".join(行們), 軸))
    else:
        紀錄 = list(逐格(軸))
    今 = datetime.date.today().isoformat()
    新檔 = not os.path.exists(檔)
    with open(檔, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if 新檔:
            w.writerow(欄位)
        for 格, 側, 對, 錯型 in 紀錄:
            w.writerow([今, 題號, a.對照, 版, 格, 側, "", "TRUE" if 對 else "FALSE", 錯型, a.j, a.m])
    print(f"寫入 {len(紀錄)} 列；覆蓋 {len(紀錄)}/{len(軸)}")


if __name__ == "__main__":
    main()
