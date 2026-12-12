import re,json
import os,glob
pre=open('pre.py',encoding='utf8').read()
secs=[]
for f in ['out_01.md','out_02.md','out_03_04.md','out_05_06.md','out_07_08.md','out_09_10.md']:
    t=open('../'+f,encoding='utf8').read()
    for sc in re.split(r'(?m)^## ',t):
        if not sc.strip():continue
        L=sc.strip().split('\n');ar=L[0].split(' — ')[0]
        parts=re.split(r'(?m)^\*\*Paragraf (\d+)\*\*\n',sc.split('### Teks',1)[1])
        secs.append((ar,[p.partition('*Terjemahan:*')[0].strip() for p in parts[2::2]]))
MAP={1:[0],2:[1,2],3:[3],4:[4,5],5:[6],6:[7,8],7:[9],8:[10],9:[11,12],10:[13]}
IDN={1:'Berbelanja',2:'Hobi',3:'Waktu',4:'Transportasi',5:'Kesehatan',6:'Syiar dan ibadah',7:'Hari-hari keagamaan',8:'Peradaban Islam',9:'Tempat-tempat Islami',10:'Era telekomunikasi'}
data={}
for n in range(1,11):
    fn='bab%d.py'%n
    if not os.path.exists(fn):continue
    g={};exec(pre+open(fn,encoding='utf8').read(),g);Q=g['Q']
    passages=[]
    for i in MAP[n]:
        passages.append({'h':secs[i][0],'p':secs[i][1]})
    data[str(n)]={'idn':'Bab %d · %s'%(n,IDN[n]),'passages':passages,'qs':Q}
J=json.dumps(data,ensure_ascii=False).replace('</','<\\/')
page='''<title>Latihan UAS Qira'ah</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="claude:search" content="Latihan soal pilihan ganda bergaya TOAFL untuk membaca bahasa Arab: pemahaman bacaan, kosakata, dan struktur kalimat, per bab, dengan pembahasan berbahasa Indonesia dan skor langsung. Bab 1 tentang belanja.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Inter:wght@400;600&display=swap">
<style>
/* layout: sticky score bar, section tabs, one question card per item, passage collapsible at top */
:root{--bg:#f6f7f5;--fg:#1d2421;--mut:#5f6b65;--card:#fff;--line:#dde2de;--accent:#1f6f5c;--soft:#e4f0ec;--ok:#1d7a46;--okbg:#e2f3e8;--bad:#b3261e;--badbg:#fbe7e5;
--ar:'Amiri','Noto Naskh Arabic','Traditional Arabic',serif;--sans:'Inter',system-ui,sans-serif}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#131816;--fg:#e8ede9;--mut:#9aa6a0;--card:#1b221f;--line:#2b3430;--accent:#5fc3a8;--soft:#1e2d28;--ok:#6fd49b;--okbg:#17301f;--bad:#f2a29c;--badbg:#3a1e1c;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#131816;--fg:#e8ede9;--mut:#9aa6a0;--card:#1b221f;--line:#2b3430;--accent:#5fc3a8;--soft:#1e2d28;--ok:#6fd49b;--okbg:#17301f;--bad:#f2a29c;--badbg:#3a1e1c;color-scheme:dark}
body{background:var(--bg);color:var(--fg);font-family:var(--sans);font-size:15px;line-height:1.6;padding-block:0;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--card)}
.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:9;background:var(--card);border-bottom:1px solid var(--line);margin:0 calc(-1*max(16px,env(safe-area-inset-left,0px)));padding:10px max(16px,env(safe-area-inset-left,0px))}
.in,.wrap{max-width:760px;margin:0 auto}
.in{display:flex;flex-direction:column;gap:8px}
.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center;justify-content:space-between}
.tabs{display:flex;gap:6px;flex-wrap:wrap}
button{font:inherit;cursor:pointer}
.tab{border:1px solid var(--line);background:var(--bg);color:var(--fg);border-radius:6px;padding:4px 12px;font-size:13px}
.tab[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:var(--card)}
.tab:disabled{opacity:.4;cursor:default}.ph{font-family:var(--ar);font-size:1.3rem;color:var(--accent);margin:14px 0 0;text-align:right}.tab:focus-visible,.opt:focus-visible,.reset:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.score{font-size:13px;color:var(--mut);font-variant-numeric:tabular-nums}
.bar{height:4px;background:var(--line);border-radius:2px;overflow:hidden}.bar i{display:block;height:100%;width:0;background:var(--accent);transition:width .2s}
h1{font-size:1.4rem;margin:24px 0 4px}
.sub{color:var(--mut);margin:0 0 16px}
details.text{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:6px 14px;margin-bottom:16px}
details.text summary{cursor:pointer;font-weight:600;padding:6px 0}
.ptxt{font-family:var(--ar);font-size:1.5rem;line-height:2.1;text-align:right;margin:6px 0 10px}
.ptxt b{font-family:var(--sans);font-size:12px;color:var(--accent);margin-left:8px}
.q{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:14px 16px;margin-bottom:12px}
.meta{display:flex;gap:8px;align-items:center;font-size:12px;color:var(--mut);margin-bottom:6px}
.chip{background:var(--soft);color:var(--accent);border-radius:4px;padding:0 8px;font-weight:600}
.qt{font-family:var(--ar);font-size:1.45rem;line-height:1.9;text-align:right;margin:0 0 8px}
.opts{display:grid;gap:6px}
.opt{display:flex;flex-direction:row-reverse;gap:10px;align-items:baseline;text-align:right;width:100%;border:1px solid var(--line);background:var(--bg);color:var(--fg);border-radius:6px;padding:6px 12px;font-family:var(--ar);font-size:1.3rem;line-height:1.7}
.opt .l{font-family:var(--sans);font-size:12px;color:var(--mut);flex:none;width:18px;text-align:center}
.opt .t{flex:1;min-width:0}
.opt:hover:not(:disabled){border-color:var(--accent)}
.opt.ok{background:var(--okbg);border-color:var(--ok)}
.opt.bad{background:var(--badbg);border-color:var(--bad)}
.opt:disabled{cursor:default;color:var(--fg)}
.exp{margin-top:10px;font-size:14px;border-top:1px dashed var(--line);padding-top:8px;color:var(--mut)}
.exp b.ok{color:var(--ok)}.exp b.bad{color:var(--bad)}
.exp .ans{font-family:var(--ar);font-size:1.2rem;color:var(--fg)}
.sum{background:var(--card);border:1px solid var(--accent);border-radius:8px;padding:16px;margin:20px 0 32px}
.sum h2{margin:0 0 6px;font-size:1.1rem}
.reset{border:1px solid var(--accent);background:var(--accent);color:var(--card);border-radius:6px;padding:6px 14px;font-size:13px}
.reset.sec{background:transparent;color:var(--accent)}
[hidden]{display:none!important}
@media (max-width:480px){.qt{font-size:1.3rem}.opt{font-size:1.2rem}}
</style>
<div class="top"><div class="in"><div class="row"><div class="tabs" id="chs"></div><div class="score" id="score"></div></div><div class="row"><div class="tabs" id="tabs"></div></div><div class="bar"><i id="bar"></i></div></div></div>
<div class="wrap"><h1 id="h"></h1><p class="sub">Soal pilihan ganda gaya TOAFL dari teks bab. Pilih jawaban, pembahasan langsung muncul. Urutan pilihan diacak tiap kali mulai.</p>
<details class="text"><summary>Teks bacaan</summary><div id="passage"></div></details>
<div id="qs"></div>
<div class="sum" id="sum" hidden><h2>Hasil</h2><p id="sumtxt"></p><button class="reset" id="again">Ulangi dengan urutan acak</button> <button class="reset sec" id="wrong">Ulangi yang salah saja</button></div></div>
<script>
const DATA=__DATA__;
const SEC={all:'Semua',fahm:'Pemahaman bacaan',mufradat:'Kosakata',tarakib:'Struktur kalimat'};
const AR=['أ','ب','ج','د'];
let cur=Object.keys(DATA)[0],bab=DATA[cur],items=[],filter='all';
const $=id=>document.getElementById(id);
function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function start(onlyWrong){
  bab=DATA[cur];const src=onlyWrong?items.filter(x=>x.picked!==null&&x.picked!==x.correct).map(x=>x.src):bab.qs;
  items=src.map(s=>{const idx=shuffle([0,1,2,3]);return{src:s,order:idx,correct:idx.indexOf(0),picked:null}});
  render();
}
function render(){
  $('h').textContent=bab.idn;
  $('passage').innerHTML=bab.passages.map(ps=>'<h3 class="ph" lang="ar" dir="rtl">'+esc(ps.h)+'</h3>'+ps.p.map((p,i)=>'<p class="ptxt" lang="ar" dir="rtl">'+esc(p)+'<b>('+(i+1)+')</b></p>').join('')).join('');
  $('chs').innerHTML=Array.from({length:10},(_,i)=>String(i+1)).map(k=>DATA[k]?'<button class="tab" data-c="'+k+'" aria-pressed="'+(k===cur)+'">'+k+'</button>':'<button class="tab" disabled title="Segera">'+k+'</button>').join('');
  document.querySelectorAll('#chs .tab[data-c]').forEach(b=>b.onclick=()=>{cur=b.dataset.c;filter='all';start(false)});
  $('tabs').innerHTML=Object.keys(SEC).filter(k=>k==='all'||bab.qs.some(x=>x.sec===k)).map(k=>'<button class="tab" data-k="'+k+'" aria-pressed="'+(k===filter)+'">'+SEC[k]+'</button>').join('');
  document.querySelectorAll('#tabs .tab').forEach(b=>b.onclick=()=>{filter=b.dataset.k;render()});
  const box=$('qs');box.innerHTML='';
  items.forEach((it,n)=>{
    if(filter!=='all'&&it.src.sec!==filter)return;
    const d=document.createElement('div');d.className='q';
    d.innerHTML='<div class="meta"><span class="chip">'+(n+1)+'</span><span>'+SEC[it.src.sec]+'</span>'+(it.src.ref?'<span>· '+(typeof it.src.ref==='number'?'paragraf '+it.src.ref:esc(it.src.ref))+'</span>':'')+'</div><p class="qt" lang="ar" dir="rtl">'+esc(it.src.q)+'</p><div class="opts"></div><div class="exp" hidden></div>';
    const o=d.querySelector('.opts');
    it.order.forEach((oi,pos)=>{const b=document.createElement('button');b.className='opt';b.type='button';b.lang='ar';b.dir='rtl';b.innerHTML='<span class="l">'+AR[pos]+'</span><span class="t">'+esc(it.src.o[oi])+'</span>';b.onclick=()=>pick(it,pos,d);o.appendChild(b)});
    if(it.picked!==null)reveal(it,d);
    box.appendChild(d);
  });
  update();
}
function pick(it,pos,d){if(it.picked!==null)return;it.picked=pos;reveal(it,d);update()}
function reveal(it,d){
  const bs=d.querySelectorAll('.opt');bs.forEach((b,i)=>{b.disabled=true;if(i===it.correct)b.classList.add('ok');else if(i===it.picked)b.classList.add('bad')});
  const e=d.querySelector('.exp'),good=it.picked===it.correct;
  e.hidden=false;e.innerHTML='<b class="'+(good?'ok':'bad')+'">'+(good?'Benar.':'Kurang tepat.')+'</b> Jawaban: <span class="ans" lang="ar" dir="rtl">'+AR[it.correct]+') '+esc(it.src.o[0])+'</span><br>'+esc(it.src.e);
}
function update(){
  const done=items.filter(x=>x.picked!==null),ok=done.filter(x=>x.picked===x.correct).length;
  $('score').textContent='Benar '+ok+' dari '+done.length+' dijawab · total '+items.length;
  $('bar').style.width=(items.length?done.length/items.length*100:0)+'%';
  const fin=done.length===items.length&&items.length>0;$('sum').hidden=!fin;
  if(fin){const p=Math.round(ok/items.length*100);$('sumtxt').textContent='Skor '+ok+'/'+items.length+' ('+p+'%). '+(p>=80?'Sudah kuat. Lanjut ke bab berikutnya.':p>=60?'Cukup baik. Ulangi soal yang salah.':'Baca ulang teks dan kosakata, lalu coba lagi.');$('wrong').hidden=ok===items.length}
}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
$('again').onclick=()=>{start(false);scrollTo(0,0)};
$('wrong').onclick=()=>{start(true);scrollTo(0,0)};
start(false);
</script>'''.replace('__DATA__',J)
open('../latihan_uas.html','w',encoding='utf8').write(page)
print(len(page))
