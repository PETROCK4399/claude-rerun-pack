# 守門：這次提交只准動 Claude 的檔案。碰到其他路徑（例如 ChatGPT 的範本二）就整個失敗、不提交。
import subprocess, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "chem6"))
OWNED = {
    "subjects/chem6/templates/chem6_template_P1.pdf", "subjects/chem6/templates/chem6_template_TTa.pdf",
    "subjects/chem6/templates/chem6_template_TSn.pdf", "subjects/chem6/templates/chem6_templates_all.txt",
    "subjects/chem6/examples/chem6_P2_quiz.pdf", "subjects/chem6/examples/chem6_P2_quiz.txt",
    "subjects/chem6/examples/chem6_P2_answers.pdf", "subjects/chem6/examples/chem6_P2_answers.txt",
    ".gitignore", "claude-inbox.zip",
}
PREFIX = ("src/",)
changed = subprocess.run(["git", "diff", "--cached", "--name-only"], capture_output=True, text=True, check=True).stdout.split()
bad = [f for f in changed if f not in OWNED and not f.startswith(PREFIX)]
for f in changed:
    print("✓" if f not in bad else "✗", f)
if bad:
    sys.exit("守門失敗：以上 ✗ 不是 Claude 的檔案，這次不提交。")
print("守門通過：只動到 Claude 的檔案。")
