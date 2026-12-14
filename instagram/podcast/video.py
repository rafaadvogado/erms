import json,subprocess,sys,os,html,tempfile
sys.path.insert(0,'/home/claude/erms/instagram')
from gerar_post import chrome
from gerar_video import FONTES, LOGO
e=html.escape
r=json.load(open('roteiro.json'))
I={
'mic':'<rect x="80" y="20" width="80" height="130" rx="40"/><path d="M50 110a70 70 0 0 0 140 0M120 180v40M80 220h80" fill="none"/>',
'urna':'<rect x="30" y="100" width="180" height="120" rx="10"/><path d="M80 100v-10h80v10M95 40l50 0 0 70-50 0z" fill="none"/><path d="M105 60h30M105 78h30"/>',
'calendario':'<rect x="25" y="45" width="190" height="170" rx="16"/><path d="M25 95h190M75 25v40M165 25v40" fill="none"/><path d="M70 140h30v30H70z" />',
'lupa':'<circle cx="100" cy="100" r="62" fill="none"/><path d="M146 146l60 60" fill="none"/>',
'relogio':'<circle cx="120" cy="120" r="95" fill="none"/><path d="M120 60v65l45 30" fill="none"/>',
'moeda':'<circle cx="120" cy="120" r="95" fill="none"/><path d="M150 80c-10-14-70-18-70 10s70 18 70 50-62 26-72 8M120 50v140" fill="none"/>',
'pausa':'<circle cx="120" cy="120" r="95" fill="none"/><path d="M95 75v90M145 75v90" fill="none"/>',
'ampulheta':'<path d="M60 25h120M60 215h120M75 25c0 70 90 70 90 95s-90 25-90 95M165 25c0 70-90 70-90 95s90 25 90 95" fill="none"/>',
'tesoura':'<circle cx="60" cy="170" r="32" fill="none"/><circle cx="60" cy="70" r="32" fill="none"/><path d="M88 155L215 45M88 85l127 110" fill="none"/>',
'balanca':'<path d="M120 25v190M70 215h100M40 60h160M40 60l-30 80h60zM200 60l-30 80h60z" fill="none"/><path d="M10 140a30 18 0 0 0 60 0zM170 140a30 18 0 0 0 60 0z"/>',
'check':'<circle cx="120" cy="120" r="95" fill="none"/><path d="M75 122l32 32 60-68" fill="none"/>'}
def quadro(c,fi,h,txt,ci,nc):
    k=fi+1
    if 'numeros' in c:
        corpo='<div class="nums">'+''.join(f'<div class="n {"on" if i<k else "off"}"><span>{e(a)}</span><b>{e(b)}</b></div>' for i,(a,b) in enumerate(c['numeros']))+'</div>'
    else:
        corpo='<ul>'+''.join(f'<li class="{"on" if i<k else "off"}">{e(x)}</li>' for i,x in enumerate(c['itens']))+'</ul>'
    hosts=''.join(f'<div class="h {"fala" if hk==h else ""}"><div class="av">{v["nome"][0]}</div><div class="hn">{v["nome"]}</div><div class="onda"><i></i><i></i><i></i><i></i><i></i></div></div>' for hk,v in r['hosts'].items())
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{FONTES}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1920px;height:1080px;overflow:hidden;background:#0f1e3a;font-family:'I';color:#efe6d2;position:relative}}
.top{{position:absolute;left:70px;top:50px;display:flex;align-items:center;gap:22px}}.top img{{width:76px;height:76px;border-radius:12px}}
.nome{{font-family:'S';font-weight:700;font-size:34px;color:#fff}}.oab{{font-size:17px;letter-spacing:3px;color:#b9c6e4;text-transform:uppercase;margin-top:4px}}
.ep{{position:absolute;right:70px;top:62px;font-size:22px;letter-spacing:3px;text-transform:uppercase;color:#b9c6e4}}.ep b{{color:#efe6d2}}
.card{{position:absolute;left:70px;top:170px;width:1180px;height:610px;background:#efe6d2;color:#0f1e3a;border-radius:30px;padding:50px 60px}}
.tag{{display:inline-block;background:#1e3d78;color:#fff;font-weight:700;font-size:22px;letter-spacing:3px;text-transform:uppercase;padding:10px 20px;border-radius:99px}}
h1{{font-family:'S';font-weight:700;font-size:62px;line-height:1.05;margin-top:24px;color:#0f1e3a}}
ul{{list-style:none;margin-top:36px}}li{{font-size:34px;line-height:1.3;padding-left:42px;position:relative;margin-bottom:20px;transition:none}}
li:before{{content:"";position:absolute;left:0;top:14px;width:18px;height:18px;border-radius:50%;background:#1e3d78}}
.off{{opacity:.15}}
.nums{{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:34px}}.n{{background:#0f1e3a;color:#fff;border-radius:20px;padding:22px 28px}}
.n span{{display:block;font-size:22px;letter-spacing:2px;text-transform:uppercase;color:#b9c6e4}}.n b{{font-family:'S';font-size:64px}}
.ic{{position:absolute;right:90px;top:200px;width:480px;height:480px;border-radius:50%;background:#1e3d78;display:flex;align-items:center;justify-content:center}}
.ic svg{{width:280px;height:280px;stroke:#efe6d2;stroke-width:14;stroke-linecap:round;stroke-linejoin:round;fill:#efe6d2}}
.hosts{{position:absolute;right:70px;top:720px;display:flex;gap:40px}}
.h{{display:flex;align-items:center;gap:14px;opacity:.45}}.h.fala{{opacity:1}}
.av{{width:64px;height:64px;border-radius:50%;background:#6a93d6;color:#0f1e3a;font-weight:700;font-size:32px;display:flex;align-items:center;justify-content:center}}
.h.fala .av{{background:#efe6d2;box-shadow:0 0 0 6px rgba(239,230,210,.3)}}.hn{{font-size:28px;font-weight:600}}
.onda{{display:flex;gap:5px;align-items:center;height:40px}}.onda i{{width:6px;background:#efe6d2;border-radius:3px;height:8px}}
.h.fala .onda i:nth-child(1){{height:18px}}.h.fala .onda i:nth-child(2){{height:34px}}.h.fala .onda i:nth-child(3){{height:24px}}.h.fala .onda i:nth-child(4){{height:38px}}.h.fala .onda i:nth-child(5){{height:16px}}
.leg{{position:absolute;left:70px;right:70px;bottom:40px;height:190px;display:flex;align-items:center;font-size:36px;line-height:1.3;color:#fff}}
.leg b{{color:#efe6d2;margin-right:14px}}
.bar{{position:absolute;left:0;bottom:0;height:8px;background:#6a93d6;width:{(ci+ (fi+1)/len(c['falas']))/nc*100:.1f}%}}
</style></head><body>
<div class="top"><img src="data:image/png;base64,{LOGO}"><div><div class="nome">Rafael de Mello Souza</div><div class="oab">Advogado · OAB/SP 352.797</div></div></div>
<div class="ep">Podcast · <b>EC 143/2026</b></div>
<div class="card"><span class="tag">{e(c['tag'])}</span><h1>{e(c['titulo'])}</h1>{corpo}</div>
<div class="ic"><svg viewBox="0 0 240 240">{I[c['icone']]}</svg></div>
<div class="hosts">{hosts}</div>
<div class="leg"><div><b>{r['hosts'][h]['nome']}:</b>{e(txt)}</div></div><div class="bar"></div></body></html>'''
os.makedirs('f',exist_ok=True)
lista=[];n=0;aud=[]
GAP=0.35
for ci,c in enumerate(r['cenas']):
    for fi,(h,t) in enumerate(c['falas']):
        hp=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False,encoding='utf-8');hp.write(quadro(c,fi,h,t,ci,len(r['cenas'])));hp.close()
        subprocess.run([chrome(),'--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1920,1080',f'--screenshot=f/{n:03d}.png','file://'+hp.name],check=True,capture_output=True,timeout=120)
        d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'a/{n:03d}.wav'],capture_output=True,text=True).stdout)
        lista.append((f'f/{n:03d}.png',d+GAP)); aud.append(f'a/{n:03d}.wav'); n+=1
with open('frames.txt','w') as fh:
    for p,d in lista: fh.write(f"file '{p}'\nduration {d:.3f}\n")
    fh.write(f"file '{lista[-1][0]}'\n")
# audio: each line padded with GAP silence
filt=''.join(f'[{i}:a]aresample=44100,apad=pad_dur={GAP}[p{i}];' for i in range(len(aud)))+''.join(f'[p{i}]' for i in range(len(aud)))+f'concat=n={len(aud)}:v=0:a=1,loudnorm=I=-16:TP=-1.5[a]'
cmd=['ffmpeg','-y','-loglevel','error']+sum([['-i',a] for a in aud],[])+['-filter_complex',filt,'-map','[a]','-c:a','aac','-b:a','160k','audio.m4a']
subprocess.run(cmd,check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','frames.txt','-i','audio.m4a','-map','0:v','-map','1:a','-vf','fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','22','-tune','stillimage','-c:a','copy','-shortest','-movflags','+faststart','podcast.mp4'],check=True)
print(sum(d for _,d in lista))
