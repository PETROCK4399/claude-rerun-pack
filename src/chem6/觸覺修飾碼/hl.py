# 語法上色：深酒紅＝元語言，純黑＝引號裡的對象語言
import html, re
E = html.escape
KW = r'\b(def|for|in|if|elif|else|while|try|except|yield|from|return|raise|not|and|or|andOnlyIf|None|True)\b'
def hl(t):
    out = []
    for l in t.split('\n'):
        m = re.match(r'^(.*?)(\s+#.*|#.*)?$', l); code, cm = m.group(1), m.group(2) or ''
        e = E(code)
        e = re.sub(r'(&quot;.*?&quot;)', r'<span class="s">\1</span>', e)
        if e.lstrip().startswith('@'): e = f'<span class="d">{e}</span>'
        else: e = re.sub(KW, r'<b>\1</b>', e)
        e = re.sub(r'(錨：\[.*?\]+)', r'<span class="a">\1</span>', e)
        e = e.replace('∴', '<span class="t">∴</span>').replace('[問]', '<b>[問]</b>').replace('□', '<span class="u">□</span>')
        ind = len(code) - len(code.lstrip(' ')); lv = ind // 4
        if lv: e = '<span class="g">    </span>' * lv + e[lv * 4:]
        out.append(e + (f'<span class="c">{E(cm)}</span>' if cm else ''))
    return '\n'.join(out)
