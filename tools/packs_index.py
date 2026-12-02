# 重寫 packs/README.md：列出所有回跑包（卷、答案、填好的母版）
import os, re, sys
R = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "."); P = os.path.join(R, "packs")
NAME = {"bio": "普生", "chem6": "普化 Ch6", "calc": "微積分"}
L = ["# 多重回跑包", "", "每一包＝一張照學校真實規格的卷＋答案＋填好的母版（AI 作答即出題的中間產物）。新包由驗收流程自動堆進來。", ""]
for subj in sorted(os.listdir(P)) if os.path.isdir(P) else []:
    d = os.path.join(P, subj)
    if not os.path.isdir(d): continue
    stems = sorted({re.sub(r"\.pdf$", "", f) for f in os.listdir(d) if f.endswith(".pdf") and not f.endswith("_answers.pdf")}, reverse=True)
    L += [f"## {NAME.get(subj, subj)}（{len(stems)} 包）", "", "| 卷 | 答案 | 填好的母版 |", "|---|---|---|"]
    for s in stems:
        ans = next((f for f in (s + "_key.txt", s + "_answers.pdf") if os.path.exists(os.path.join(d, f))), None)
        fil = s + "_filled.json" if os.path.exists(os.path.join(d, s + "_filled.json")) else None
        L.append(f"| [{s}]({subj}/{s}.pdf) | " + (f"[{ans}]({subj}/{ans})" if ans else "—") + " | " + (f"[json]({subj}/{fil})" if fil else "—") + " |")
    L.append("")
open(os.path.join(P, "README.md"), "w").write("\n".join(L))
print("\n".join(L))
