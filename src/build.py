import re,html
files=['out_01.md','out_02.md','out_03_04.md','out_05_06.md','out_07_08.md','out_09_10.md']
txt=''.join(open(f,encoding='utf8').read().rstrip()+'\n\n' for f in files)
secs=[s for s in re.split(r'(?m)^## ',txt) if s.strip()]
e=html.escape
nav=[];body=[]
for i,s in enumerate(secs,1):
    lines=s.strip().split('\n')
    ar,idn=lines[0].split(' — ',1)
    sid=f's{i}'
    nav.append(f'<a href="#{sid}"><span class="ar">{e(ar.split(":")[0])}</span><small>{e(idn.split(" (")[0])}</small></a>')
    out=[f'<section id="{sid}"><header><h2 class="ar" lang="ar" dir="rtl">{e(ar)}</h2><p class="idn">{e(idn)}</p></header>']
    rest='\n'.join(lines[1:])
    m=re.search(r'### Kosakata\n(.*?)(?=### Teks)',rest,re.S)
    if m:
        rows=[l for l in m.group(1).split('\n') if l.startswith('|')][2:]
        out.append('<details class="vocab" open><summary>Kosakata</summary><table>')
        for r in rows:
            c=[x.strip() for x in r.strip('|').split('|')]
            out.append(f'<tr><td class="ar" lang="ar" dir="rtl">{e(c[0])}</td><td>{e(c[1])}</td></tr>')
        out.append('</table></details>')
    t=rest.split('### Teks',1)[1]
    for p in re.split(r'(?m)^\*\*Paragraf (\d+)\*\*\n',t)[1:]:
        pass
    parts=re.split(r'(?m)^\*\*Paragraf (\d+)\*\*\n',t)
    for n,chunk in zip(parts[1::2],parts[2::2]):
        a,_,tr=chunk.partition('*Terjemahan:*')
        out.append(f'<article class="para"><span class="n">{n}</span><p class="ar" lang="ar" dir="rtl">{e(a.strip())}</p><p class="tr">{e(tr.strip())}</p></article>')
    out.append('</section>')
    body.append('\n'.join(out))
page=f'''<title>Qira'ah bab 1-10</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="claude:search" content="Teks bacaan bahasa Arab berharakat dari buku Al-Qira'ah Al-Arabiyyah lil-Nathiqin bi Ghairiha (Ubaidah Khalil Asy-Syabli), pelajaran 1 sampai 10, dengan kosakata dan terjemahan Indonesia per paragraf. Terjemahan bisa disembunyikan untuk latihan membaca.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Inter:wght@400;600&display=swap">
<style>
/* layout: sticky lesson bar on top, single reading column, Arabic large above its translation */
:root{{--bg:#f6f7f5;--fg:#1d2421;--mut:#5f6b65;--card:#fff;--line:#dde2de;--accent:#1f6f5c;--soft:#e4f0ec;
--ar:'Amiri','Noto Naskh Arabic','Traditional Arabic',serif;--sans:'Inter',system-ui,sans-serif}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#131816;--fg:#e8ede9;--mut:#9aa6a0;--card:#1b221f;--line:#2b3430;--accent:#5fc3a8;--soft:#1e2d28;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#131816;--fg:#e8ede9;--mut:#9aa6a0;--card:#1b221f;--line:#2b3430;--accent:#5fc3a8;--soft:#1e2d28;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font-family:var(--sans);font-size:15px;line-height:1.6;padding-block:0;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}}
body::before{{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--card)}}
.wrap{{max-width:760px;margin:0 auto}}
.top{{position:sticky;top:env(safe-area-inset-top,0px);z-index:9;background:var(--card);border-bottom:1px solid var(--line);margin:0 calc(-1*max(16px,env(safe-area-inset-left,0px)));padding:10px max(16px,env(safe-area-inset-left,0px))}}
.top .in{{max-width:760px;margin:0 auto;display:flex;flex-direction:column;gap:8px}}
.nav{{display:flex;gap:6px;overflow-x:auto;padding-bottom:2px}}
.nav a{{flex:none;text-decoration:none;color:var(--fg);border:1px solid var(--line);border-radius:6px;padding:3px 10px;display:flex;flex-direction:column;align-items:center;line-height:1.3}}
.nav a:hover,.nav a:focus-visible{{border-color:var(--accent);outline:none;background:var(--soft)}}
.nav small{{color:var(--mut);font-size:11px;white-space:nowrap}}
.nav .ar{{font-size:17px}}
.ctl{{display:flex;gap:14px;flex-wrap:wrap;font-size:13px;color:var(--mut)}}
.ctl label{{display:flex;gap:6px;align-items:center;cursor:pointer}}
h1{{font-size:1.5rem;margin:28px 0 4px;text-wrap:balance}}
.sub{{color:var(--mut);margin:0 0 8px}}
section{{margin-top:40px;scroll-margin-top:110px}}
section header{{border-bottom:2px solid var(--accent);padding-bottom:8px;margin-bottom:14px}}
h2{{font-size:1.9rem;margin:0;font-weight:700;line-height:1.5}}
.idn{{margin:0;color:var(--accent);font-weight:600}}
.ar{{font-family:var(--ar)}}
.vocab{{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:6px 14px;margin-bottom:16px}}
.vocab summary{{cursor:pointer;font-weight:600;padding:6px 0}}
.vocab table{{width:100%;border-collapse:collapse}}
.vocab td{{padding:5px 8px;border-top:1px solid var(--line);vertical-align:top}}
.vocab td.ar{{font-size:1.35rem;width:50%}}
.para{{position:relative;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:14px 16px 14px 44px;margin-bottom:12px}}
.n{{position:absolute;left:12px;top:14px;width:22px;height:22px;border-radius:50%;background:var(--soft);color:var(--accent);font-size:12px;font-weight:600;display:grid;place-items:center}}
.para .ar{{font-size:1.65rem;line-height:2.2;margin:0 0 8px;text-align:right}}
.tr{{margin:0;color:var(--mut);border-top:1px dashed var(--line);padding-top:8px}}
.hide-tr .tr{{display:none}} .hide-v .vocab{{display:none}}
footer{{margin:40px 0 32px;color:var(--mut);font-size:12px}}
@media (max-width:480px){{.para{{padding-left:16px}}.n{{position:static;margin-bottom:6px}}.para .ar{{font-size:1.45rem}}}}
</style>
<div class="top"><div class="in"><nav class="nav">{''.join(nav)}</nav>
<div class="ctl"><label><input id="t1" type="checkbox" checked> Terjemahan</label><label><input id="t2" type="checkbox" checked> Kosakata</label></div></div></div>
<div class="wrap"><h1>القراءة العربية للناطقين بغيرها — bab 1 sampai 10</h1>
<p class="sub">Teks, kosakata, dan terjemahan Indonesia dari buku Ubaidah Khalil Asy-Syabli. Matikan "Terjemahan" untuk berlatih membaca dulu.</p>
{''.join(body)}
<footer>Teks Arab disalin dari buku. Beberapa kejanggalan cetak di buku sengaja dibiarkan. Soal latihan tidak disertakan.</footer></div>
<script>
const r=document.body;
document.getElementById('t1').onchange=e=>r.classList.toggle('hide-tr',!e.target.checked);
document.getElementById('t2').onchange=e=>r.classList.toggle('hide-v',!e.target.checked);
</script>'''
open('reader.html','w',encoding='utf8').write(page)
print(len(secs),len(page))
