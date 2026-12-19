#!/usr/bin/env python3
"""Gera o vídeo vertical (1080x1920, MP4) da notícia do dia para Reels, YouTube Shorts e TikTok,
na mesma identidade visual de gerar_post.py.

Uso: python3 gerar_video.py POST.json PASTA_SAIDA
POST.json: o mesmo do gerar_post.py; opcionais para a CAPA: "chamada" (gancho curto, *palavra* em amarelo), "selo" (ex.: "Atenção", "Confirmado"), "subchamada"
  {"etiqueta": "INSS · Tema", "titulo": "...", "pontos": ["...", "..."], "data": "AAAA-MM-DD"}
Saída: PASTA_SAIDA/video.mp4 (H.264, 30 fps, sem áudio: a música pode ser escolhida no próprio app)

Roteiro: título -> cada ponto aparece em sequência -> quadro final com o site.
O conteúdo fica dentro da zona segura dos apps (topo, rodapé e lateral direita ficam
cobertos pelos botões e pela legenda nos Reels/Shorts/TikTok).
"""
import html, json, os, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from gerar_post import b64, chrome  # noqa: E402

FONTES = ''.join(f"@font-face{{font-family:'{f}';font-weight:{w};src:url(data:font/woff2;base64,{b64('fonts/' + a)}) format('woff2')}}"
                 for f, w, a in [('S', 600, 'serif-600.woff2'), ('S', 700, 'serif-700.woff2'), ('I', 400, 'inter-400.woff2'),
                                 ('I', 600, 'inter-600.woff2'), ('I', 700, 'inter-700.woff2')])
LOGO = b64('logo.png')
FADE = 0.45


def quadro(post, etapa, final=False):
    """etapa = quantos pontos já aparecem (0 = só o título)."""
    e = html.escape
    d = post.get('data', '')
    data = f'{d[8:10]}/{d[5:7]}/{d[0:4]}' if len(d) == 10 else ''
    tit = len(post['titulo'])
    tam = 100 if tit < 40 else 88 if tit < 60 else 78
    pontos = post.get('pontos', [])[:4]
    lis = ''.join(f'<li class="{"on" if i < etapa else "off"}{" atual" if i == etapa - 1 and not final else ""}">{e(p)}</li>'
                  for i, p in enumerate(pontos))
    fim = '' if not final else f"""<div class="fim"><div class="caixa">
<div class="k">Leia a notícia completa</div><div class="site">rafaelmsouza.adv.br</div>
<div class="k2">Siga <b>@rafaadvogado</b> para mais notícias do INSS</div><div class="info">Conteúdo informativo</div></div></div>"""
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{FONTES}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;background:#0f1e3a;font-family:'I';color:#efe6d2;position:relative}}
.faixa{{position:absolute;left:0;right:0;top:0;height:560px;background:#1e3d78}}
.faixa:after{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(45deg,rgba(255,255,255,.035) 0 2px,transparent 2px 46px),repeating-linear-gradient(-45deg,rgba(255,255,255,.035) 0 2px,transparent 2px 46px)}}
.wrap{{position:absolute;left:80px;right:160px;top:260px;bottom:430px;display:flex;flex-direction:column}}
.top{{display:flex;align-items:center;gap:24px}}
.top img{{width:110px;height:110px;border-radius:14px;box-shadow:0 10px 30px rgba(0,0,0,.35)}}
.nome{{font-family:'S';font-weight:700;font-size:44px;color:#fff;line-height:1.05}}
.oab{{font-size:21px;letter-spacing:4px;color:#b9c6e4;margin-top:8px;text-transform:uppercase}}
.etq{{margin-top:120px;align-self:flex-start;background:#efe6d2;color:#0f1e3a;font-weight:700;font-size:26px;letter-spacing:3px;text-transform:uppercase;padding:12px 24px;border-radius:99px}}
h1{{font-family:'S';font-weight:700;font-size:{tam}px;line-height:1.04;color:#fff;margin-top:34px}}
ul{{list-style:none;margin-top:56px}}
li{{font-size:40px;line-height:1.34;color:#e7ecf6;padding-left:46px;position:relative;margin-bottom:28px}}
li:before{{content:"";position:absolute;left:0;top:18px;width:20px;height:20px;border-radius:50%;background:#6a93d6}}
li.off{{opacity:0}}
li.atual{{color:#fff;font-weight:600}}
li.atual:before{{background:#efe6d2}}
.rod{{margin-top:auto;border-top:2px solid rgba(239,230,210,.25);padding-top:26px;display:flex;justify-content:space-between;font-size:26px;color:#cfd8ea}}
.rod b{{color:#efe6d2;font-weight:600}}
.fim{{position:absolute;inset:0;background:rgba(10,20,40,.86);display:flex;align-items:center;justify-content:center;padding:0 160px 200px 80px}}
.caixa{{background:#efe6d2;color:#0f1e3a;border-radius:28px;padding:70px 60px;text-align:center;width:100%}}
.k{{font-size:34px;font-weight:600;letter-spacing:1px}}
.site{{font-family:'S';font-weight:700;font-size:72px;margin:18px 0 34px;color:#1e3d78}}
.k2{{font-size:32px;line-height:1.35}}
.info{{font-size:24px;letter-spacing:3px;text-transform:uppercase;margin-top:34px;color:#4a5a7a}}
</style></head><body><div class="faixa"></div><div class="wrap">
<div class="top"><img src="data:image/png;base64,{LOGO}"><div><div class="nome">Rafael de Mello Souza</div><div class="oab">Advogado · OAB/SP 352.797</div></div></div>
<div class="etq">{e(post.get('etiqueta', 'INSS · Notícia'))}</div>
<h1>{e(post['titulo'])}</h1>
<ul>{lis}</ul>
<div class="rod"><div><b>@rafaadvogado</b><br>rafaelmsouza.adv.br</div><div style="text-align:right">{data}<br>Conteúdo informativo</div></div>
</div>{fim}</body></html>"""


def png(html_txt, destino):
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as f:
        f.write(html_txt)
    subprocess.run([chrome(), '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    '--window-size=1080,1920', f'--screenshot={destino}', 'file://' + f.name], check=True, capture_output=True, timeout=120)
    os.unlink(f.name)


VOZ_DIR = os.environ.get('VOZ_DIR', '/home/claude/tts')
TROCAS = [(r'\b[Aa]o INSS\b', 'para o INSS'), (r'\bEC\s*(\d+)', r'Emenda Constitucional \1'), (r'\bRPVs\b', 'érre pê vês'), (r'\bRPV\b', 'érre pê vê'),
          (r'\bINSS\b', 'I N S S'), (r'\bSTF\b', 'ésse tê éfe'), (r'\bSTJ\b', 'ésse tê jota'), (r'\bOAB\b', 'ó á bê'),
          (r'\bBPC\b', 'bê pê cê'), (r'\bTNU\b', 'tê ene u'), (r'\bCNIS\b', 'cenís'), (r'\bDOU\b', 'Diário Oficial'),
          (r'(\d+)\s*[x×]\s*(\d+)', r'\1 a \2'), (r'\bnº\s*', 'número '), (r'§+\s*', 'parágrafo '), (r'R\$\s*([\d.,]+)', r'\1 reais')]
MESES_N = ['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro']


def falar(txt):
    import re
    txt = txt.replace('\u00a0', ' ')
    txt = re.sub(r'\b(\d{1,2})/(\d{1,2})(?:/(\d{4}))?\b', lambda m: f"{int(m.group(1))} de {MESES_N[int(m.group(2))-1]}" + (f" de {m.group(3)}" if m.group(3) else ''), txt)
    for a, b in TROCAS:
        txt = re.sub(a, b, txt)
    return txt


def narrar(textos, tmp):
    """Gera um .wav por etapa com a voz Piper; devolve [(caminho, duração)] ou None se a voz não existir."""
    modelo = os.path.join(VOZ_DIR, os.environ.get('VOZ', 'pt_BR-faber-medium') + '.onnx')
    if not os.path.exists(modelo):
        return None
    res = []
    for i, tx in enumerate(textos):
        w = os.path.join(tmp, f'a{i}.wav')
        subprocess.run([sys.executable, '-m', 'piper', '-m', modelo, '-f', w], input=falar(tx).encode(), check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', w],
                                 capture_output=True, text=True).stdout.strip())
        res.append((w, d))
    return res



# ---------------------------------------------------------------- legenda em tela + capa chamativa (19/12/2026)
import re as _re
AMARELO = '#ffd23f'
DESTAQUE = _re.compile(r'(R\$\s?[\d.,]+(?:\s?(?:mil|milhões|bilhões))?|\d+(?:[.,]\d+)*\s?%|\d{1,2}/\d{1,2}(?:/\d{2,4})?|\b\d+(?:[.,]\d+)*\s?(?:dias(?: úteis)?|anos|meses|mil)\b|\bINSS\b|\bBPC\b|\bSTF\b|\bCNJ\b|\bEC 143\b)')


def realce(txt):
    """Escapa e pinta de amarelo números, valores, datas e siglas; *texto* também vira destaque."""
    out, pos = [], 0
    partes = _re.split(r'(\*[^*]+\*)', txt)
    for pt in partes:
        if pt.startswith('*') and pt.endswith('*'):
            out.append(f'<span class="hl">{html.escape(pt[1:-1])}</span>')
            continue
        pos = 0
        for m in DESTAQUE.finditer(pt):
            out.append(html.escape(pt[pos:m.start()]))
            out.append('<span class="hl">' + html.escape(m.group(0)).replace(' ', '&nbsp;') + '</span>')
            pos = m.end()
        out.append(html.escape(pt[pos:]))
    return ''.join(out)


def pedacos(txt, maxc=40):
    """Quebra a fala em trechos curtos (até ~2 linhas na tela), respeitando pontuação."""
    txt = txt.replace('*', '').replace('\u00a0', ' ').strip()
    blocos = [b.strip() for b in _re.split(r'(?<=[.;!?])\s+', txt) if b.strip()]
    res = []
    for b in blocos:
        palavras, cur = b.split(), ''
        for w in palavras:
            if cur and len(cur) + 1 + len(w) > maxc:
                res.append(cur); cur = w
            else:
                cur = (cur + ' ' + w).strip()
        if cur:
            res.append(cur)
    # evita trecho órfão de 1 palavra curta
    out = []
    for r in res:
        if out and (len(r) <= 14 or len(out[-1]) <= 14) and len(out[-1]) + len(r) + 1 <= maxc + 16:
            out[-1] += ' ' + r
        else:
            out.append(r)
    # não termina trecho com palavra curta solta (e, de, a, à, os…): passa para o próximo
    for k in range(len(out) - 1):
        ws = out[k].split()
        while len(ws) > 2 and len(ws[-1]) <= 3 and not _re.search(r'\d', ws[-1]) and not ws[-1].endswith((',', ':', '.')):
            out[k + 1] = ws.pop() + ' ' + out[k + 1]
        out[k] = ' '.join(ws)
    return out


def quadro_leg(post, etapa, total, legenda, final=False):
    e = html.escape
    tit = len(post['titulo'])
    tam = 66 if tit < 45 else 58 if tit < 65 else 52
    cont = '' if etapa == 0 or final else f'<div class="cont">{etapa}<span>/{total}</span></div>'
    fim = '' if not final else f"""<div class="fim"><div class="caixa">
<div class="k">Leia a notícia completa</div><div class="site">rafaelmsouza.adv.br</div>
<div class="k2">Siga <b>@rafaadvogado</b> para mais notícias do INSS</div><div class="info">Conteúdo informativo</div></div></div>"""
    leg = '' if final or not legenda else f'<div class="leg"><div class="txt">{realce(legenda)}</div></div>'
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{FONTES}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;background:#0f1e3a;font-family:'I';color:#efe6d2;position:relative}}
.faixa{{position:absolute;left:0;right:0;top:0;height:600px;background:linear-gradient(180deg,#1e3d78,#173266)}}
.faixa:after{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(45deg,rgba(255,255,255,.035) 0 2px,transparent 2px 46px),repeating-linear-gradient(-45deg,rgba(255,255,255,.035) 0 2px,transparent 2px 46px)}}
.wrap{{position:absolute;left:80px;right:150px;top:250px;bottom:420px;display:flex;flex-direction:column}}
.top{{display:flex;align-items:center;gap:22px}}
.top img{{width:92px;height:92px;border-radius:12px;box-shadow:0 10px 30px rgba(0,0,0,.35)}}
.nome{{font-family:'S';font-weight:700;font-size:38px;color:#fff;line-height:1.05}}
.oab{{font-size:19px;letter-spacing:4px;color:#b9c6e4;margin-top:6px;text-transform:uppercase}}
.etq{{margin-top:56px;align-self:flex-start;background:{AMARELO};color:#0f1e3a;font-weight:700;font-size:26px;letter-spacing:3px;text-transform:uppercase;padding:12px 24px;border-radius:99px}}
h1{{font-family:'Inter';font-weight:800;font-size:{tam}px;line-height:1.08;color:#fff;margin-top:26px;letter-spacing:-.5px}}
.cont{{position:absolute;right:150px;top:700px;font-family:'Inter';font-weight:800;font-size:64px;color:{AMARELO}}}
.cont span{{color:rgba(239,230,210,.45);font-size:40px}}
.leg{{position:absolute;left:70px;right:140px;top:860px;height:520px;display:flex;align-items:center;justify-content:center}}
.leg .txt{{font-family:'Inter';font-weight:800;font-size:82px;line-height:1.14;color:#fff;text-align:center;letter-spacing:-1px;
  background:rgba(5,12,28,.72);border-radius:26px;padding:34px 40px;box-shadow:0 18px 50px rgba(0,0,0,.45);-webkit-box-decoration-break:clone}}
.hl{{color:{AMARELO}}}
.rod{{position:absolute;left:80px;right:150px;bottom:420px;border-top:2px solid rgba(239,230,210,.25);padding-top:22px;display:flex;justify-content:space-between;font-size:26px;color:#cfd8ea}}
.rod b{{color:#efe6d2;font-weight:600}}
.fim{{position:absolute;inset:0;background:rgba(10,20,40,.88);display:flex;align-items:center;justify-content:center;padding:0 150px 200px 80px}}
.caixa{{background:#efe6d2;color:#0f1e3a;border-radius:28px;padding:70px 56px;text-align:center;width:100%}}
.k{{font-size:34px;font-weight:600}}
.site{{font-family:'Inter';font-weight:800;font-size:60px;margin:18px 0 34px;color:#1e3d78}}
.k2{{font-size:32px;line-height:1.35}}
.info{{font-size:24px;letter-spacing:3px;text-transform:uppercase;margin-top:34px;color:#4a5a7a}}
</style></head><body><div class="faixa"></div><div class="wrap">
<div class="top"><img src="data:image/png;base64,{LOGO}"><div><div class="nome">Rafael de Mello Souza</div><div class="oab">Advogado · OAB/SP 352.797</div></div></div>
<div class="etq">{e(post.get('etiqueta', 'INSS · Notícia'))}</div>
<h1>{e(post['titulo'].replace('*', ''))}</h1></div>{cont}{leg}
<div class="rod"><div><b>@rafaadvogado</b> · rafaelmsouza.adv.br</div><div>Conteúdo informativo</div></div>{fim}</body></html>"""


def capa_html(post):
    """Capa/miniatura chamativa (1080x1920; tudo importante dentro do recorte 3:4 central, y 240–1680)."""
    e = html.escape
    cham = post.get('chamada') or post['titulo']
    n = len(cham.replace('*', ''))
    tam = 140 if n < 32 else 124 if n < 46 else 108 if n < 62 else 94
    selo = post.get('selo') or 'Atenção'
    sub = post.get('subchamada', '')
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{FONTES}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;background:#0b1730;font-family:'Inter';position:relative}}
.bg{{position:absolute;inset:0;background:radial-gradient(circle at 80% 18%,rgba(255,210,63,.20),transparent 45%),radial-gradient(circle at 10% 90%,rgba(42,91,180,.55),transparent 55%),
  repeating-linear-gradient(45deg,rgba(255,255,255,.03) 0 2px,transparent 2px 46px)}}
.wrap{{position:absolute;left:84px;right:84px;top:300px;bottom:270px;display:flex;flex-direction:column}}
.meio{{margin:auto 0;display:flex;flex-direction:column}}
.selo{{align-self:flex-start;background:#e63946;color:#fff;font-weight:800;font-size:44px;letter-spacing:4px;text-transform:uppercase;padding:14px 30px;border-radius:14px;transform:rotate(-2deg);box-shadow:0 12px 30px rgba(230,57,70,.4)}}
.etq{{margin-top:34px;color:{AMARELO};font-weight:700;font-size:32px;letter-spacing:4px;text-transform:uppercase}}
h1{{font-weight:900;font-size:{tam}px;line-height:1.02;color:#fff;margin-top:22px;letter-spacing:-2px;text-transform:uppercase;text-shadow:0 8px 30px rgba(0,0,0,.45)}}
h1 .hl{{color:{AMARELO}}}
.sub{{margin-top:34px;font-weight:600;font-size:44px;line-height:1.2;color:#dfe7f6}}
.ass{{display:flex;align-items:center;gap:22px;border-top:3px solid {AMARELO};padding-top:30px}}
.ass img{{width:96px;height:96px;border-radius:12px}}
.nome{{font-family:'S';font-weight:700;font-size:42px;color:#fff}}
.oab{{font-size:22px;letter-spacing:4px;color:#b9c6e4;margin-top:6px;text-transform:uppercase}}
</style></head><body><div class="bg"></div><div class="wrap">
<div class="meio"><div class="selo">{e(selo)}</div><div class="etq">{e(post.get('etiqueta', 'INSS'))}</div>
<h1>{realce(cham)}</h1>{f'<div class="sub">{e(sub)}</div>' if sub else ''}</div>
<div class="ass"><img src="data:image/png;base64,{LOGO}"><div><div class="nome">Rafael de Mello Souza</div><div class="oab">Advogado · OAB/SP 352.797</div></div></div>
</div></body></html>"""


def render(post, saida):
    """Vídeo com narração e LEGENDA EM TELA sincronizada (trechos curtos) + capa chamativa."""
    os.makedirs(saida, exist_ok=True)
    tmp = tempfile.mkdtemp()
    pontos = post.get('pontos', [])[:4]
    textos = [post.get('fala_titulo') or post.get('titulo', '').replace('*', '')] + list(pontos) + \
             [post.get('fala_final', 'Leia a notícia completa no site rafaelmsouza.adv.br.')]
    falas = narrar(textos, tmp) if post.get('voz', True) else None
    cenas, slots = [], []   # cenas: (png, duração)
    for i, tx in enumerate(textos):
        final = i == len(textos) - 1
        dur_audio = falas[i][1] if falas else max(3.2, len(tx) / 15)
        slot = dur_audio + 0.7 + (0.25 if i == 0 else 0.35)
        slots.append(slot)
        atraso = 0.25 if i == 0 else 0.35
        if final:
            pth = os.path.join(tmp, f'c{i}_f.png'); png(quadro_leg(post, i, len(pontos), '', True), pth)
            cenas.append((pth, slot)); continue
        trechos = pedacos(tx)
        pesos = [max(4, len(falar(t))) for t in trechos]
        tot = sum(pesos); t0 = 0.0
        for j, (t, w) in enumerate(zip(trechos, pesos)):
            d = dur_audio * w / tot + (atraso if j == 0 else 0)
            if j == len(trechos) - 1:
                d = slot - t0
            pth = os.path.join(tmp, f'c{i}_{j}.png'); png(quadro_leg(post, i, len(pontos), t), pth)
            cenas.append((pth, d)); t0 += d
    lista = os.path.join(tmp, 'lista.txt')
    with open(lista, 'w') as f:
        for pth, d in cenas:
            f.write(f"file '{pth}'\nduration {d:.3f}\n")
        f.write(f"file '{cenas[-1][0]}'\n")
    out = os.path.join(saida, 'video.mp4')
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lista]
    filtros = ['[0:v]fps=30,format=yuv420p[out]']
    mapa = ['-map', '[out]']
    if falas:
        ini = 0.0
        for w, _ in falas:
            cmd += ['-i', w]
        for i, (w, _) in enumerate(falas):
            ms = int((ini + (0.35 if i else 0.25)) * 1000)
            filtros.append(f'[{1 + i}:a]aresample=44100,adelay={ms}|{ms}[a{i}]')
            ini += slots[i]
        filtros.append(''.join(f'[a{i}]' for i in range(len(falas))) + f'amix=inputs={len(falas)}:normalize=0,loudnorm=I=-16:TP=-1.5,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[aout]')
        mapa += ['-map', '[aout]', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-ac', '2']
    cmd += ['-filter_complex', ';'.join(filtros)] + mapa + ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
            '-r', '30', '-movflags', '+faststart', '-t', f'{sum(slots):.2f}', out]
    subprocess.run(cmd, check=True)
    capa = os.path.join(saida, 'capa.png')
    png(capa_html(post), capa)
    return [out, capa]


def render_antigo(post, saida):

    os.makedirs(saida, exist_ok=True)
    tmp = tempfile.mkdtemp()
    pontos = post.get('pontos', [])[:4]
    etapas = [(0, False, 3.5)]
    for i, p in enumerate(pontos, 1):
        etapas.append((i, False, max(3.2, min(6.5, len(p) / 15 + 1.2))))  # tempo de leitura
    etapas.append((len(pontos), True, 4.0))
    falas = None
    if post.get('voz', True):
        textos = [post.get('titulo', '')] + list(pontos) + [post.get('fala_final', 'Leia a notícia completa no site rafaelmsouza.adv.br.')]
        falas = narrar(textos, tmp)
        if falas:
            etapas = [(k, fim, max(dur, falas[n][1] + 0.7)) for n, (k, fim, dur) in enumerate(etapas)]
    imgs = []
    for n, (k, fim, dur) in enumerate(etapas):
        p = os.path.join(tmp, f'q{n}.png')
        png(quadro(post, k, fim), p)
        imgs.append((p, dur))
    # cada quadro dura dur + FADE (o fade come FADE do seguinte)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error']
    for p, dur in imgs:
        cmd += ['-loop', '1', '-framerate', '30', '-t', f'{dur + FADE:.2f}', '-i', p]
    filtros, ant, t = [], '[0:v]', 0.0
    for i in range(1, len(imgs)):
        t += imgs[i - 1][1]
        filtros.append(f'{ant}[{i}:v]xfade=transition=fade:duration={FADE}:offset={t:.2f}[v{i}]')
        ant = f'[v{i}]'
    filtros.append(f'{ant}format=yuv420p[out]')
    out = os.path.join(saida, 'video.mp4')
    mapa = ['-map', '[out]']
    if falas:
        nv, ini = len(imgs), 0.0
        for w, _ in falas:
            cmd += ['-i', w]
        for i, (w, _) in enumerate(falas):
            ms = int((ini + (0.35 if i else 0.25)) * 1000)
            filtros.append(f'[{nv + i}:a]aresample=44100,adelay={ms}|{ms}[a{i}]')
            ini += imgs[i][1]
        filtros.append(''.join(f'[a{i}]' for i in range(len(falas))) + f'amix=inputs={len(falas)}:normalize=0,loudnorm=I=-16:TP=-1.5,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[aout]')
        mapa += ['-map', '[aout]', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-ac', '2']
    cmd += ['-filter_complex', ';'.join(filtros)] + mapa + ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
            '-r', '30', '-movflags', '+faststart', '-shortest' if not falas else '-y', out]
    subprocess.run(cmd, check=True)
    # capa (primeiro quadro com todos os pontos) para usar como miniatura, se quiser
    capa = os.path.join(saida, 'capa.png')
    png(quadro(post, len(pontos)), capa)
    return [out, capa]


if __name__ == '__main__':
    print('\n'.join(render(json.load(open(sys.argv[1], encoding='utf-8')), sys.argv[2])))
