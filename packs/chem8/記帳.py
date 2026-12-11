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
    "z01": ("Q12+Q19", ["不限鍵型", "排除離子鍵"]),
    "z02": ("Q10+Q156", ["寫成 <", "寫成 >"]),
    "z03": ("Q14+Q18", ["Cl 對 I", "As 對 Cl", "N 對 Cl"]),
    "z04": ("Q27+Q145", ["10 電子一組", "18 電子一組", "跨 Ar、Kr 組態"]),
    "z05": ("Q32+Q36", ["只比大小", "問 2+／2− 對 1+／1− 幾倍"]),
    "z06": ("Q34+Q161", ["MCl", "MCl₂"]),
    "z07": ("Q47+Q165", ["用表列值", "題給 C–H = 314"]),
    "z08": ("Q48+Q51", ["H–F", "Br–F", "A₂ 與 AB = 2x"]),
    "z09": ("Q46+Q42", ["C–O、C=O、C≡O", "F₂ 對 Cl₂"]),
    "z10": ("Q77+Q78", ["BF₃ 不足", "NO 奇數", "SF₄、XeCl₂ 超出"]),
    "z11": ("Q53+Q72", ["CH₃O 奇數", "NO 奇數", "N₂H₆ 偶數"]),
    "z12": ("Q87+Q84", ["CS₂ 挑結構", "N₃⁻ 挑結構", "CN⁻ 只有一種"]),
    "z13": ("Q90+Q99", ["H₂O 彎曲", "CO₂ 直線", "BF₃ 平面三角", "CCl₄ 四面體"]),
    "z14": ("Q92+Q79", ["SF₄ 1 對", "NH₃ 1 對", "XeF₄ 2 對", "XeCl₂ 3 對"]),
    "z15": ("Q112+Q116", ["BeF₃⁻ 0 對", "SF₄ 1 對", "XeOF₂ 2 對", "XeF₂ 3 對"]),
    "z16": ("Q107+Q137", ["CO₂ 2 區", "HCN 2 區", "NO₂⁻ 3 區", "XeF₂ 5 區"]),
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
