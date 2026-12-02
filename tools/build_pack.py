# 用文字建設回跑包：packs/<科>/README.md
#   一、知識架構（機會產量＝章節）  二、元語言考卷（母版＋區、zip、圖）  三、錯誤預測（回跑虛擬碼）
import json, os, re, runpy, sys
R = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "."); sys.path.insert(0, os.path.join(R, "src", "calc"))
plain = lambda s: re.sub(r"\s*≙\s*", "；", s)

def latest_paper(s):
    d = os.path.join(R, "packs", s, "卷"); fs = sorted(f for f in os.listdir(d) if f.endswith("_filled.json")) if os.path.isdir(d) else []
    return (f[:-12], json.load(open(os.path.join(d, f)))) if (fs := fs[-1:]) and (f := fs[0]) else (None, None)

def exam_section(s, stem, p):
    L = ["## 二、元語言考卷（母版做出區、zip、圖）", "", f"卷：[{stem}.pdf](卷/{stem}.pdf)｜填好的母版：[json](卷/{stem}_filled.json)", "", "| 區 | 名 | 題 | zip（同機制、換一個變數） | 圖 |", "|---|---|---|---|---|"]
    for z in p["zones"]:
        qs = z["qs"]; zp = "、".join(f"Q{a:02d}／Q{b:02d}" for a, b in (x[:2] for x in z.get("zip", []))) or "—"
        g = z.get("圖"); L.append(f"| {z['id']} | {z['名']} | " + ", ".join(f"Q{q:02d}" for q in qs) + f" | {zp} | " + (f"縱軸 {g['y']}，橫軸 " + "、".join(g['x']) if g else "—") + " |")
    return L + [""]

def scene_section(sc):   # 總則 2.0.3：考卷修飾現實
    L = ["## 四、最小場景（考卷修飾現實）", "", "整份卷的題目共用一個世界。每一站是一個 ▶ 呼叫點：在現實裡看到它，就呼叫那幾題，取回動作。", ""]
    if not isinstance(sc, dict): return L + ["待填。", ""]
    L += [f"**世界**：{sc['世界']}", "", f"卷：{sc['卷']}", "", "| 站 | 題 | 角色 | ▶ 呼叫點 | 動作 |", "|---|---|---|---|---|"]
    for st in sc["站"]:
        iv = set(st.get("介入", []))
        qs = "、".join(q + ("（介入）" if q in iv else "") for q in st["題"])
        L.append(f"| {st['站']} | {qs} | {st['角色']}題 | {st['▶']} | {st['動作']}" + (f"（{st['備註']}）" if st.get("備註") else "") + " |")
    return L + ["", f"**結果**：{sc['結果']}", ""]

def write(s, title, arch, exam, pred, pk):
    k = json.load(open(pk)); k["錯誤預測"] = pred["串"]; json.dump(k, open(pk, "w"), ensure_ascii=False, indent=1)
    L = [f"# {title}", "", "這一包用文字建三件事：機會產量做出知識架構，母版做出有區、有 zip、有圖的元語言考卷，回跑虛擬碼讓 AI 預測你會在哪裡錯。", ""]
    L += arch + exam + pred["文"] + scene_section(k.get("最小場景")) + ["## 回跑虛擬碼", "", "```", *k["回跑虛擬碼"], "```", "", "AI 的自動改版記在 [自動改版.md](自動改版.md)；人類在對話裡的決定記在 [改版紀錄.md](../../改版紀錄.md)。", ""]
    open(os.path.join(os.path.dirname(pk), "README.md"), "w").write("\n".join(L))

# ───────── 普化 Ch6 ─────────
def chem6():
    T = open(os.path.join(R, "subjects/chem6/templates/chem6_templates_all.txt")).read()
    C = re.findall(r'契約(6[A-G])\s*=\s*契約[^(]*\(鏈 = "([^"]+)"(?:,\s*\n?\s*突變 = \[([^\]]*)\]\)(?:[ \t]*#[ \t]*([^\n]*))?)?', T)
    names = json.load(open(os.path.join(R, "packs/chem6/pack.json")))["機會產量"]
    A = ["## 一、知識架構（機會產量＝章節）", "", "章節一圈一圈往外加：後一章用到前一章的全部公式。", ""]
    for i, (cid, chain, mut, why) in enumerate(C):
        nm = next((n for n in names if n.startswith(cid)), cid)
        A.append(f"**{nm}**")
        A.append(f"- 公式鏈：{plain(chain)}")
        if mut: A.append(f"- 常見錯法：{mut.strip()}" + (f"（{why.strip()}）" if why.strip() else ""))
        A.append(f"- 接到：" + ("前面全部章節，" if i else "") + ("下一章 " + C[i + 1][0] if i + 1 < len(C) else "本章終點"))
        A.append("")
    stem, p = latest_paper("chem6"); X = exam_section("chem6", stem, p)
    # 錯誤預測：每題從錯選項裡挑 ⚑ 最常見的那個
    W = {"對象": 6, "層級": 5, "方向": 4, "條件": 2, "必要": 1, "手誤": 1}
    sys.argv = ["x", "/tmp/_pack_chem6"]; g = runpy.run_path(os.path.join(R, "src/chem6/p2zip6.py"))
    rows, s = [], ""
    for it in g["items"]:
        wrong = [(W.get(t, 0), i, t, why) for i, (_, t, why) in enumerate(it["選"]) if t]
        w, i, t, why = max(wrong, key=lambda x: (x[0], -x[1])); s += "ABCDE"[i]
        rows.append(f"| Q{it['n']:02d} | {it['答']} | {'ABCDE'[i]} | {t} | {why} |")
    P = ["## 三、錯誤預測（回跑虛擬碼）", "", "規則：每題的錯選項都標了 ⚑；預測你會錯配到 ⚑ 最常見的那一個。常見度取自 Ch6 β α01–α34 的實際錯配次數：對象 6、層級 5、方向 4、條件 2、必要 1、手誤 1。", "",
         f"程式預測你在這些題目會錯配：`{' '.join(s[i:i+5] for i in range(0, len(s), 5))}`", "", "| 題 | 正解 | 預測錯配 | ⚑ | 錯在哪 |", "|---|---|---|---|---|", *rows, ""]
    write("chem6", "普化 Ch6 回跑包", A, X, {"串": s, "文": P}, os.path.join(R, "packs/chem6/pack.json"))

# ───────── 微積分 ─────────
def calc():
    import calcdata
    CT = open(os.path.join(R, "src/calc/mother_calc.py")).read()
    K = {cid: (mut, why) for cid, mut, why in re.findall(r'契約(F\d+)\s*=.*?突變 = \[([^\]]*)\]\)\s*#\s*([^\n]*)', CT, re.S)}
    A = ["## 一、知識架構（機會產量＝章節）", "", "章節照母版 TT 的 7 區（課本章名待換）。每一區是一條通式鏈，後一區建在前一區上。", ""]
    for i, z in enumerate(calcdata.TT["zones"]):
        mut, why = K.get(z["契約"], ("", ""))
        A += [f"**{z['id']}　{z['名']}**", "- 通式鏈：" + "；".join(re.sub(r"\s*≙\s*", "，對應", x) for x in z["鏈"]), f"- 常見錯法：{mut}（{why}）" if mut else "- 常見錯法：—"]
        if z.get("謎團"): A.append(f"- 謎團（鏈外，本卷不出）：{z['謎團']}")
        A.append("")
    stem, p = latest_paper("calc"); X = exam_section("calc", stem, p)
    LINE = {"條件": 1, "對象": 1, "範圍": 1, "分工": 2, "層級": 2, "手誤": 2, "必要": 3, "方向": 4}
    zc = [re.split(r"[、,，]", K.get(z["契約"], ("", ""))[0])[0].strip() or "手誤" for z in calcdata.TT["zones"]]
    rows, s = [], ""
    for zi, z in enumerate(p["zones"]):
        f = zc[zi] if zi < len(zc) else "手誤"
        for q in z["qs"]:
            ln = LINE.get(f, 2); s += str(ln); rows.append(f"| Q{q:02d} | {z['名']} | 第 {ln} 行 | {f} |")
    P = ["## 三、錯誤預測（回跑虛擬碼）", "", "微積分沒有選項，所以預測的是你會卡在 0–4 行的哪一行。規則：取該區契約的第一個突變；條件、對象、範圍卡在第 1 行（代入題目條件），分工、層級、手誤卡在第 2 行（套法則），必要卡在第 3 行（漏檢前提或漏項），方向卡在第 4 行（終值的號）。", "",
         f"程式預測你在這些題目會卡在第幾行：`{' '.join(s[i:i+5] for i in range(0, len(s), 5))}`", "", "| 題 | 區 | 預測卡住 | ⚑ |", "|---|---|---|---|", *rows, ""]
    write("calc", "微積分回跑包", A, X, {"串": s, "文": P}, os.path.join(R, "packs/calc/pack.json"))

def bio():
    M = open(os.path.join(R, "subjects/bio/manifest.md")).read()
    ring = re.findall(r"^(Ch\d+)\s+＋?\[([^\]]*)\]", M, re.M)
    rng = dict(re.findall(r"(Ch\d+) (Q\d+–\d+)", M))
    names = json.load(open(os.path.join(R, "packs/bio/pack.json")))["機會產量"]
    A = ["## 一、知識架構（機會產量＝章節）", "", "七章一章一區。錯法一圈一圈往外加：後一章沿用前面所有章的 ⚑，再加上自己的那一圈。", ""]
    for i, (ch, flags) in enumerate(ring):
        nm = next((n for n in names if n.split()[0] == ch), ch)
        A += [f"**{nm}**" + (f"（{rng[ch]}）" if ch in rng else ""), f"- 這一章新加的錯法：{flags}", "- 沿用：" + ("前面各章全部的 ⚑" if i else "（第一章，起點）"), ""]
    stem, p = latest_paper("bio")
    X = exam_section("bio", stem, p) if p else ["## 二、元語言考卷（母版做出區、zip、圖）", "", "四卷圖文的 P₁ 全卷已在 [卷/](卷/)；等第一張 `data/bio/p2_01.json` 進來，驗收後這裡自動列出區、zip、圖。", "", f"四卷頁：[普生期末](../../index.html#bio)", ""]
    P = ["## 三、錯誤預測（回跑虛擬碼）", "", "規則：每題預測你會錯配到「屬於這一章新加那一圈 ⚑」的錯選項（例如 Ch12 題預測計數錯、Ch13 題預測 MI／MII 互換）；沒有就退回前一圈。", "",
         "錯配串要等第一張 bio P₂ JSON 進來、每個錯選項都標好 ⚑ 才能算出來。" if not p else "", ""]
    write("bio", "普生四卷圖文回跑包", A, X, {"串": "", "文": P}, os.path.join(R, "packs/bio/pack.json"))

chem6(); calc(); bio(); print("ok")
