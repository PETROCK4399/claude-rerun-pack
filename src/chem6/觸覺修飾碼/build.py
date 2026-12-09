import sys, re, html, subprocess, unicodedata, random, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
from hl import hl
from data import FACES, Q
from calls import CALL
E = html.escape
OUT = os.environ.get("OUT", os.path.join(HERE, "out"))
FONTS = os.environ.get("FONTS", os.path.join(HERE, "fonts"))   # 見 README：npm pack 兩個手寫字型後解開到這裡
CSS_LINKS = (f'<link rel="stylesheet" href="file://{FONTS}/x_lxgw-wenkai-tc-webfont-1.2.0/package/lxgwwenkaitc-regular.css">'
             f'<link rel="stylesheet" href="file://{FONTS}/x_fontsource-caveat-5.3.1/package/400.css">')

def w(s): return sum(2 if unicodedata.east_asian_width(c) in 'WF' else 1 for c in s)

def strline(ind, key, val, lim=62):
    """key = "val"，太長就在空白處切成隱式串接。"""
    head = f'{ind}{key} = '
    if w(head) + w(val) + 2 <= lim: return [f'{head}"{val}"']
    words, lines, cur = val.split(' '), [], ''
    pad = ' ' * len(head)
    for wd in words:
        t = (cur + ' ' + wd) if cur else wd
        if w(pad) + w(t) + 3 > lim and cur:
            lines.append(cur + ' '); cur = wd
        else: cur = t
    lines.append(cur)
    out = [f'{head}"{lines[0]}"'] + [f'{pad}"{l}"' for l in lines[1:]]
    return out

def listline(ind, key, items, lim=62):
    head = f'{ind}{key} = ['
    pad = ' ' * len(head)
    out, cur = [], head
    for i, it in enumerate(items):
        tok = f'"{it}"' + (', ' if i < len(items) - 1 else ']')
        if w(cur) + w(tok) > lim and cur.strip() not in (head.strip(),):
            out.append(cur.rstrip()); cur = pad + tok
        else: cur += tok
    out.append(cur)
    return out

HEAD = r'''# 普化第六章｜觸覺修飾碼｜精選 48 題｜四支柱
from 四支柱 import 題, 模組, 回報, ifAndOnlyIf
# 右半是 AI 的虛擬字跡，與左邊同一列的題目對齊
#   框＝題幹原文（對象語言）；一句＝機制或算式
#   劃線＝刪去的選項，後面接理由；∴＝收尾
# 人只做一件事：不同意的地方動筆改
# 子代理：每區最後的 □ 是你的工作，依 讀數 填 回報 四格'''

def face_html(fid, fname, qs, scene, gap, first):
    parts = []
    if first:
        parts.append(f'<pre class="code u">{hl(HEAD)}</pre>')
    parts.append(f'<div class="h u">{fid}｜{E(fname)}</div>')
    pre = [f'@ifAndOnlyIf("{fid}", 契約{fid}, 上限=3)',
           f'def 區_{fid}():    # if 族 == "{fname}"']
    pre += listline('    for 號 in ', '', [q for q in qs]) if False else []
    qlist = ', '.join(f'"{q}"' for q in qs)
    # for 行：自己排
    head = '    for 號 in ['; pad = ' ' * len(head); cur = head; lines = []
    for i, q in enumerate(qs):
        tok = f'"{q}"' + (', ' if i < len(qs) - 1 else ']:')
        if w(cur) + w(tok) > 62: lines.append(cur.rstrip()); cur = pad + tok
        else: cur += tok
    lines.append(cur); pre += lines
    parts.append(f'<pre class="code u">{hl(chr(10).join(pre))}</pre>')
    rnd = random.Random(fid)
    for i, q in enumerate(qs):
        d = Q[q]
        kw = 'if' if i == 0 else 'elif'
        L = [f'        {kw} 號 == "{q}":']
        L += strline('            ', '錨', d['錨'])
        L += strline('            ', '讀法', d['讀法'])
        if d['選']: L += listline('            ', '選', d['選'])
        L.append('            yield 題(號, 錨, 讀法)')
        boxes = ''.join(f'<span class="bx" style="transform:rotate({rnd.uniform(-1.2,1.2):.2f}deg)">{E(b)}</span>' for b in d['框'])
        dels = ''.join(f'<span class="dl"><span class="x">{E(o)}</span> {E(r)}</span>' for o, r in d['刪'])
        hw = (f'<div class="hw"><div class="fr">{boxes}</div><div class="tl">{E(d["推"])}</div>'
              + (f'<div class="dls">{dels}</div>' if dels else '')
              + f'<div class="sv">∴ {E(d["收"])}</div></div>')
        parts.append(f'<pre class="code u" data-q="{q}">{hl(chr(10).join(L))}</pre>')
        parts.append(hw.replace('<div class="hw">', f'<div class="hw u" data-q="{q}" style="margin-bottom:{gap}mm">', 1))
    name, sc, rd = scene
    M = [f'    m = 模組("{name}", 掛=區_{fid},']
    M += strline('             ', '讀數', rd)
    M[-1] += ')'
    M += ['    return m.交回(側="□", 某人做="□",', '                  錯配的小麻煩="□", 真理那一半="□")']
    parts.append(f'<pre class="code u">{hl(chr(10).join(M))}</pre>')
    parts.append(f'<div class="m u"><div class="mh">模組 {E(name)}｜{fid}</div><div class="sc">某人{E(sc[2:] if sc.startswith("某人") else sc)}</div></div>')
    for q in qs:
        t, r = CALL[q]
        C = [f'    ▶ 呼叫("{q}", 時刻="{t}",', f'           讀數="{r}")']
        parts.append(f'<template data-q="{q}">{hl(chr(10).join(C))}</template>')
    return ''.join(parts)

JS = r"""<script>
document.fonts.ready.then(function(){
 var mm=96/25.4, PH=194*mm-2*mm;
 var units=[].slice.call(document.querySelectorAll('.u'));
 var tpl={}; [].slice.call(document.querySelectorAll('template')).forEach(function(t){tpl[t.dataset.q]=t.innerHTML;});
 var used={}, lastQ=null, y=0, plan=[];
 function outer(el){var cs=getComputedStyle(el);return el.getBoundingClientRect().height+parseFloat(cs.marginTop)+parseFloat(cs.marginBottom);}
 units.forEach(function(el){
   var h=outer(el);
   if(y>0 && y+h>PH){ plan.push([el,lastQ]); y=0; }
   y+=h; if(el.dataset.q) lastQ=el.dataset.q;
 });
 plan.push([null,lastQ]);
 var FILL=window.FILL||[];
 var G='<span class="g">    </span>';
 function filler(n,q,end){
   if(!n||n<1) return null;
   var qs=[];
   if(end){ [].slice.call(document.querySelectorAll('template')).forEach(function(t){ if(!used[t.dataset.q]) qs.push(t.dataset.q); }); }
   else if(q && !used[q]) qs=[q];
   var out=[], left=n;
   qs.forEach(function(k){
     if(left<6) return;
     used[k]=1;
     out.push(tpl[k]); out.push(G+G); out.push(G+'    return {"值": "□", "動作": "□"}'); out.push(G); left-=5;
   });
   while(left-->0) out.push(out.length? G+G : G);
   var p=document.createElement('pre'); p.className='code fill'; p.innerHTML=out.join('\n'); return p;
 }
 plan.forEach(function(x,i){
   var el=x[0], f=filler(FILL[i],x[1],!el);
   if(el){ if(f) el.parentNode.insertBefore(f,el); el.style.breakBefore='page'; }
   else if(f) document.body.appendChild(f);
 });
 document.title='PLAN '+plan.length;
});
</script>"""
CSS = '''@page{size:A4 landscape;margin:7mm 9mm 9mm}
@page{@bottom-right{content:"普化 Ch6 觸覺修飾碼｜%s｜" counter(page) " / " counter(pages);font-size:7.5pt;color:#666;font-family:"Noto Sans CJK TC"}}
body{margin:0;font-family:"Noto Sans Mono CJK TC",monospace;color:#111}
pre{margin:0;color:#7a1530;font-size:6.9pt;line-height:1.12;white-space:pre}
.c{color:#7a1530}pre.fill{color:#7a1530;break-inside:avoid}.s{color:#000}.d{color:#7a1530;font-weight:700}.u{color:#999}.t,.a{color:#7a1530}
.g{display:inline-block;width:4ch;border-left:.4pt solid #bbb;height:1.12em;vertical-align:top}
.u{break-inside:avoid}pre.code,.hw{width:132mm}.hw{margin-left:12ch}
.h{font-family:"Noto Sans CJK TC";color:#7a1530;font-weight:700;font-size:8.3pt;margin:1.2mm 0 .4mm}
.hw{font-family:"Caveat","LXGW WenKai TC",cursive;color:#2b2b2b;font-size:9.6pt;line-height:1.18}
.fr{display:flex;flex-wrap:wrap;gap:1mm 2.2mm;margin-bottom:.6mm}
.bx{display:inline-block;border:.7pt solid #333;border-radius:1.6mm;padding:0 1.4mm;font-size:10.5pt}
.tl{font-family:"LXGW WenKai TC","Caveat";font-size:8.6pt}
.dls{font-family:"LXGW WenKai TC";font-size:8.2pt;margin-top:.3mm}
.dl{display:inline-block;margin-right:3.5mm}
.x{font-family:"Caveat","LXGW WenKai TC";font-size:10pt;text-decoration:line-through;text-decoration-thickness:.8pt}
.sv{font-family:"LXGW WenKai TC","Caveat";font-size:8.8pt;margin-top:.3mm}
.m{border:.9pt dotted #111;width:58mm;margin:1.4mm 0 1mm 4ch;padding:.6mm 1.4mm;font-family:"Noto Sans CJK TC";font-size:6.9pt;line-height:1.3;break-inside:avoid}
.mh{font-weight:700;color:#7a1530;border-bottom:.6pt dotted #888;margin-bottom:.4mm;padding-bottom:.3mm}
.sc{color:#000;line-height:1.45}
'''

def render(i, gap, fill=None):
    fid, fname, qs, scene = FACES[i]
    body = face_html(fid, fname, qs, scene, gap, i == 0)
    H = f'<!DOCTYPE html><html><head><meta charset="utf-8">{CSS_LINKS}<style>{CSS % fid}</style></head><body>{body}<script>window.FILL={json.dumps(fill or [])};</script>{JS}</body></html>'
    hp = os.path.join(OUT, f'{fid}.html'); pp = hp.replace('.html', '.pdf')
    open(hp, 'w').write(H)
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=4000", f"--print-to-pdf={pp}", "file://" + hp], capture_output=True)
    n = int(subprocess.run(["pdfinfo", pp], capture_output=True, text=True).stdout.split('Pages:')[1].split()[0])
    return n, pp

def leftovers(pp):
    out=subprocess.run(["pdftotext","-bbox",pp,"-"],capture_output=True,text=True).stdout
    pages=re.split(r'<page ',out)[1:]
    res=[]
    for pg in pages:
        ys=[float(m) for m in re.findall(r'yMax="([\d.]+)"',pg)]
        ys=[v for v in ys if v<560]   # 去掉頁尾
        bottom=max(ys) if ys else 20
        res.append((569.8-bottom)/72*25.4)
    return res

LH=6.9*1.12/72*25.4
OUT = os.environ.get("OUT", os.path.join(HERE, "out"))
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    gap=float(os.environ.get("GAP","0.8"))
    for i, f in enumerate(FACES):
        n, pp = render(i, gap, [])
        left = leftovers(pp)
        fill=[max(0,int((mm-2.5)/LH)) for mm in left]
        n2, pp = render(i, gap, fill)
        print(f[0], "pages", n, n2, "fill", fill)

    from pypdf import PdfWriter
    w = PdfWriter()
    for f in FACES: w.append(os.path.join(OUT, f[0] + ".pdf"))
    dst = os.path.join(ROOT, "packs", "chem6", "卷", "chem6_觸覺修飾碼_6A-6G.pdf")
    w.write(dst); print("寫入", dst)
    from calls import CALL
    J = {"科": "普化", "章": "Ch6", "卷": "chem6_觸覺修飾碼_6A-6G",
         "說明": "最小場景呼叫點：▶ 時刻＝某人在現實裡碰到的那一刻；讀數＝當下要看的量；回傳＝值與動作，由人或子代理填。碰到時在 packs/樣本.json 記一筆 @。",
         "區們": [{"區": fid, "族": name, "模組": mod, "場景": sc, "讀數": rd,
                  "呼叫點": [{"題": q, "錨": Q[q]["錨"], "讀法": Q[q]["讀法"], "時刻": CALL[q][0], "讀數": CALL[q][1],
                            "回傳": {"值": "□", "動作": "□"}} for q in qs]} for fid, name, qs, (mod, sc, rd) in FACES]}
    jp = dst.replace(".pdf", "_呼叫點.json")
    json.dump(J, open(jp, "w"), ensure_ascii=False, indent=1); print("寫入", jp)
