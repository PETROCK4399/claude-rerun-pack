# 普化 Ch6 建置：只重畫 Claude 的檔案。ChatGPT 的檔案不在 CLAUDE_OWNED 裡，永遠不會被寫入。
import os, sys, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(HERE, "out"); os.environ["OUT"] = OUT
os.makedirs(os.path.join(OUT, "tpl"), exist_ok=True)
CLAUDE_OWNED = {  # 產出檔 ≙ 倉庫路徑（白名單）
    "tpl/template_Ch6_P1.pdf":  "subjects/chem6/templates/chem6_template_P1.pdf",
    "tpl/template_Ch6_TTa.pdf": "subjects/chem6/templates/chem6_template_TTa.pdf",
    "tpl/template_Ch6_TSn.pdf": "subjects/chem6/templates/chem6_template_TSn.pdf",
    "tpl/templates_Ch6_all.txt": "subjects/chem6/templates/chem6_templates_all.txt",
    "p2/Ch6_P2_quiz.pdf":    "subjects/chem6/examples/chem6_P2_quiz.pdf",
    "p2/Ch6_P2_quiz.txt":    "subjects/chem6/examples/chem6_P2_quiz.txt",
    "p2/Ch6_P2_answers.pdf": "subjects/chem6/examples/chem6_P2_answers.pdf",
    "p2/Ch6_P2_answers.txt": "subjects/chem6/examples/chem6_P2_answers.txt",
}
for s in ("mother_ch6.py", "p2build.py"):
    subprocess.run([sys.executable, os.path.join(HERE, s)], cwd=HERE, check=True)
for src, dst in CLAUDE_OWNED.items():
    shutil.copyfile(os.path.join(OUT, src), os.path.join(ROOT, dst))
    print("寫入", dst)
