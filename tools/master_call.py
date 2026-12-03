# 總呼叫：把三科最新一卷的題目，排進同一個早上的 @ 決策點（packs/總呼叫.json）
#   python3 tools/master_call.py [倉庫根目錄]   ↵ 寫 packs/總呼叫.md；印出沒對上的題
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from scene_fmt import map_paper, scene_for_paper
R = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, ".."))
TAG = {"calc": "微", "chem6": "化", "bio": "生"}
OVACT = {}

def latest(s):
    d = os.path.join(R, "packs", s, "卷")
    fs = [f for f in os.listdir(d) if re.search(r"_P2_\d+_filled\.json$", f)] if os.path.isdir(d) else []
    if not fs: return None, None
    f = max(fs, key=lambda x: int(re.search(r"_P2_(\d+)_", x).group(1)))
    return f[:-12], json.load(open(os.path.join(d, f)))

def squeeze(tag, qs):   # 連號縮成 Q35–Q42
    out, run = [], []
    def flush():
        if not run: return
        out.append(f"{tag}{run[0]}" if len(run) < 3 else f"{tag}{run[0]}–{run[-1]}");
        if 1 < len(run) < 3: out.extend(f"{tag}{q}" for q in run[1:])
    num = lambda q: int(q[1:]) if re.fullmatch(r"Q\d+", q) else None
    for q in qs:
        if run and num(q) is not None and num(run[-1]) is not None and num(q) == num(run[-1]) + 1: run.append(q); continue
        flush(); run = [q]
    flush(); return out

def build():
    M = json.load(open(os.path.join(R, "packs", "總呼叫.json")))
    maps, papers, miss, orphan = {}, {}, [], []; global OVACT; OVACT = {}
    for s in TAG:
        sc = json.load(open(os.path.join(R, "packs", s, "pack.json")))["最小場景"]
        t, d = latest(s)
        if not d: continue
        papers[s] = t
        m, ms = map_paper(sc, d["items"] + d.get("nonchoice", []) + d.get("calc", []), s, d.get("zones"))
        maps[s] = m; miss += [f"{TAG[s]}{q}" for q in ms]
        ov = os.path.join(R, "packs", s, "卷", f"{t}_場景.json")
        if os.path.exists(ov):
            for st_name, o in json.load(open(ov))["站"].items(): OVACT[(s, st_name)] = o.get("動作")
        used = {mod[1] for dp in M["決策點"] for mod in dp["模組"] if mod[0] == s}
        orphan += [f"{TAG[s]}：{n}" for n, v in m.items() if v and n not in used]
    L = [f"# 世界：{M['世界']}", "# 卷：" + "、".join(papers.values()),
         "# 用法：遇到一個處境，先在這裡找 ▶ 對得上的 @，再展開那張卷下方的最小場景，看普通人與訓練有素差在哪。", ""]
    for dp in M["決策點"]:
        L.append(f"{dp['@']}" + (f"    # ▶ {dp['▶']}" if dp["▶"] != "—" else "    # 不由人呼叫"))
        for s, st, name, act in dp["模組"]:
            qs = ", ".join(squeeze(TAG[s], maps.get(s, {}).get(st, [])))
            act = OVACT.get((s, st)) or act
            L.append(f"def {name}({qs}): ..." if dp["@"] == "@程式" else (f'def {name}(): pass    # 這張卷沒有題落在這裡' if not qs else f'def {name}({qs}): return {{"動作": "{act}"}}'))
        L.append("")
    return M, "\n".join(L).rstrip(), miss, orphan

def story(papers):
    """總呼叫的敘事版（packs/總呼叫_敘事.md，人寫的）。第一行「卷：…」要和三科最新一卷一致，否則標待重寫。"""
    p = os.path.join(R, "packs", "總呼叫_敘事.md")
    if not os.path.exists(p): return None, "總呼叫敘事待寫"
    head, body = open(p).read().split("\n", 1)
    want = "卷：" + "、".join(papers)
    return body.strip(), (None if head.strip() == want else f"敘事寫的是「{head.strip()[2:]}」，最新卷已換成「{want[2:]}」：敘事待重寫")

if __name__ == "__main__":
    M, code, miss, orphan = build()
    _papers = [latest(s)[0] for s in TAG if latest(s)[0]]
    STORY, STALE = story(_papers)
    md = ["# 總呼叫", "", "三科最新一卷的題目，排進同一個早上的 @ 決策點。人類在 ▶ 呼叫點呼叫 @，取回動作；@程式 由程式呼叫。各科的最小場景是掛在這些 @ 底下的子模組（見各包 pack.json 的 `總呼叫` 欄）。", "",
          *([STORY, ""] if STORY else []), *([f"> ⚠ {STALE}", ""] if STALE else []),
          "## 程式碼版", "", "```python", code, "```", "", "## 偏序", "", M["偏序"]["說明"] + "。", "", "## 分對話展開", "", "一個對話只展開一個 @，開場句：", "", "> " + M["開場句"].replace("{@}", "@停車"), ""]
    if miss: md += [f"**沒有站的題（寫自動改版）**：{'、'.join(miss)}", ""]
    if orphan: md += [f"**有題但沒掛進總呼叫的站**：{'、'.join(orphan)}", ""]
    open(os.path.join(R, "packs", "總呼叫.md"), "w").write("\n".join(md))
    from scene_fmt import scene_code
    PAGES = "https://petrock4399.github.io/claude-rerun-pack/packs/"
    T = ["回跑包｜總呼叫與最小場景（純文字版，給 AI 讀）", "",
         "做題前，先讀完本檔：總呼叫、考卷修飾現實兩段、該科最小場景。知道每一題在現實裡由哪個 @ 呼叫，再開始作答。",
         "非模組時刻（沒有 @ 能乾淨回傳動作）一對一處理：沒有呼叫點用序列、0 行邊界用增長、兩模組打架用對立、結果不等於回傳用樞紐；碰到時只記一行 @? 。", "",
         "這份檔案是 AI 的讀本：一份總呼叫（三科合一的 @ 決策點），加上三科各自的最小場景（掛在總呼叫的 @ 底下的子模組）。",
         "規則：人類在 ▶ 呼叫點呼叫 @決策點，取回動作；@程式 由程式呼叫。動作一題一句：寫本題的值讓那一站的動作多了什麼差別；寫不出差別就寫自動改版。",
         "題目依機制對應到站（微積分看族 F1–F14，普化看知識面 6A–6G 與題幹關鍵字，普生看章與關鍵字），題號由程式依最新一卷排好。", "",
         "== 一、總呼叫（敘事版：某人手持三張卷的一天）==", "", *([STORY] if STORY else []), *([f"⚠ {STALE}"] if STALE else []), "",
         "== 一之二、總呼叫（程式碼版）==", "", code, "", "偏序：" + M["偏序"]["說明"] + "。", "開場句（一個對話只展開一個 @）：" + M["開場句"], ""]
    if miss: T += ["沒有站的題（寫自動改版）：" + "、".join(miss), ""]
    T += ["== 考卷修飾現實：每卷兩段，第一句就是結果（正解的增益：錯配的後果＝3:2），題號見下方程式碼 ==", ""]
    for s in ("calc", "chem6", "bio"):
        t, _ = latest(s)
        p = os.path.join(R, "packs", s, "卷", f"{t}_修飾現實.txt") if t else ""
        T += [open(p).read().strip() if p and os.path.exists(p) else f"{s}：最新一卷 {t} 的考卷修飾現實待寫", ""]
    for i, (s, nm) in enumerate((("calc", "微積分"), ("chem6", "普化 Ch6"), ("bio", "普生")), 2):  # 程式碼版
        k = json.load(open(os.path.join(R, "packs", s, "pack.json"))); sc = k["最小場景"]
        T += [f"== {'二三四'[i-2]}、{nm}最小場景（子模組；每站的總呼叫：" + "、".join(sorted({st.get('總呼叫', '?') for st in sc['站']})) + "）==", "",
              scene_code(scene_for_paper(sc, R, s, latest(s)[0]) or sc), "", "結果：" + (scene_for_paper(sc, R, s, latest(s)[0]) or sc)["結果"]]
        t, _ = latest(s)
        if t: T.append(f"最新一卷：{t}｜題本純文字：{PAGES}{s}/%E5%8D%B7/{t}.txt")
        if k.get("回跑包頁"): T.append(f"回跑包頁：{k['回跑包頁']}")
        T.append("")
    open(os.path.join(R, "packs", "總呼叫.txt"), "w").write("\n".join(T))
    print(code); print("沒有站：", miss, "｜沒掛進總呼叫：", orphan)
