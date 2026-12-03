# 前卷差距：從每科「最新一張已驗證的卷」量出差距，寫成 packs/<科>/前卷差距.md，給下一張卷取材
#   python3 tools/gap.py [倉庫根目錄]
# 新卷不只從 Campbell／課本取材，要從前一張卷的差距開始量起：
#   每站的「差距」（訓練有素 對上 普通人）、普通人犯的錯配、這站的題號，是下一張卷的出題起點。
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from scene_fmt import scene_for_paper
R = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, ".."))
NAME = {"bio": "普生", "chem6": "普化 Ch6", "chem7": "普化 Ch7", "chem8": "普化 Ch8", "calc": "微積分"}

def prev_paper(s):
    """最新一張有 _解.json（已驗證）的卷。"""
    d = os.path.join(R, "packs", s, "卷")
    ts = [f[:-len("_解.json")] for f in os.listdir(d) if f.endswith("_解.json")] if os.path.isdir(d) else []
    return max(ts, key=lambda t: int(re.search(r"_P2_(\d+)$", t).group(1)) if re.search(r"_P2_(\d+)$", t) else -1) if ts else None

def gaps(s):
    t = prev_paper(s)
    if not t: return None, []
    sc = json.load(open(os.path.join(R, "packs", s, "pack.json")))["最小場景"]
    sp = scene_for_paper(sc, R, s, t); out = []
    for st in sp["站"]:
        it = st.get("互動")
        if not it or not st["題"]: continue
        out.append({"站": st["站"], "題": st["題"], "普通人": it["普通人"], "AI說": it["AI說"], "差距": it["差距"]})
    return t, out

if __name__ == "__main__":
    for s in NAME:
        t, G = gaps(s)
        L = [f"# 前卷差距｜{NAME[s]}", ""]
        if not t:
            L.append("還沒有已驗證的卷：新卷照母版與課本出題。")
        else:
            L += [f"前卷：**{t}**（已驗證）。下一張卷要從這裡量起：每站挑普通人的錯配當起點，出題把差距再縮小一格。",
                  "",
                  "規則：新卷 JSON 頂層寫 `\"前卷\": \"" + t + "\"`；至少三分之一的題加 `\"承\": \"站名｜前卷題號\"`，表示這題從那一站的差距出發（換一個變數、換一個情境，或往錯配的下一步追問）。",
                  ""]
            for g in G:
                L += [f"## {g['站']}（前卷 {'、'.join(g['題'])}）", "", f"- 普通人（錯配）：{g['普通人']}", f"- 訓練有素（AI 說）：{g['AI說']}", f"- 差距：{g['差距']}", ""]
        open(os.path.join(R, "packs", s, "前卷差距.md"), "w").write("\n".join(L) + "\n")
        print(s, t, len(G), "站")
