"""Doutor Agenda — motor de artes (feed 1080x1350 e reels 1080x1920).

Uso dentro de semanas/AAAA-MM-DD/build.py:
    import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'engine'))
    from lib import *
    page('p1_1', body_html, bg='g')          # gera html/p1_1.html (feed)
    reel('r1', total_seconds, body_html)      # gera html/r1.html (reels, use scene()/move())
Depois: node engine/render.js <pasta_da_semana>  e  bash engine/make_reels.sh <pasta_da_semana>
"""
import os

ENGINE = os.path.dirname(os.path.abspath(__file__))
A = 'file://' + os.path.join(ENGINE, 'assets')          # caminho absoluto dos assets
OUT = os.path.join(os.getcwd(), 'html')                   # build.py roda de dentro da pasta da semana

# Paleta oficial — identidade petróleo + blush (aprovada por Ted e Helô em 03/12/2026)
# 60% petróleo/off-white · 30% blush · 10% rosé/terracota
PETROLEO, PETROLEO_ESC, PETROLEO_CLARO = '#1F4E5A', '#163A43', '#2A6878'
BLUSH, BLUSH_CLARO, ROSE, TERRACOTA = '#F1D6CF', '#F8EAE5', '#DFA190', '#A3553B'
OFFWHITE, GRAFITE, CINZA = '#F8F4F2', '#26323A', '#56636A'
# Nomes antigos mantidos para compatibilidade com semanas anteriores (agora apontam para a paleta nova)
VERDE, AMARELO, VERDE_ESC, VERDE_CLARO, VERDE_SUAVE, BRANCO = PETROLEO, ROSE, PETROLEO_ESC, BLUSH, BLUSH_CLARO, OFFWHITE
ROSA = '#E8559A'   # só para Outubro Rosa (detalhe), nunca como cor principal

# Cores antigas (verde/amarelo) → paleta nova. Aplicado em todo HTML gerado, inclusive estilos inline.
TRANS = {
    '#009632': PETROLEO, '#00642b': PETROLEO_ESC, '#ffcd00': ROSE, '#e8f5e8': BLUSH_CLARO,
    '#b8d8b0': BLUSH, '#1f4d2e': GRAFITE, '#3a6b4a': CINZA, '#ffffff': OFFWHITE,
}

# Texto proibido pelo posicionamento (docs: claude/posicionamento-doutor-agenda.md)
PROIBIDO = ['sus', 'sem plano', 'quem nunca teve plano', 'popular', 'barato', 'barata', 'preço acessível',
            'preços acessíveis', 'preço mais acessível', 'preços mais acessíveis', 'cabe no bolso']

FONTS = ''.join(
    f"@font-face{{font-family:P;font-weight:{w};src:url({A}/fonts/poppins-latin-{w}-normal.woff2)}}"
    for w in (400, 600, 700, 800, 900)) + ''.join(
    f"@font-face{{font-family:F;font-weight:{w};src:url({A}/fonts/fraunces-latin-{w}-normal.woff2)}}"
    for w in (500, 600))

SOMBRA = '0 14px 36px rgba(22,58,67,.18)'

CSS = FONTS + """
*{margin:0;padding:0;box-sizing:border-box}
body{width:%(w)dpx;height:%(h)dpx;font-family:P,sans-serif;overflow:hidden;color:#26323A}
.c{position:relative;width:%(w)dpx;height:%(h)dpx;overflow:hidden}
.g{background:#1F4E5A}.y{background:#F1D6CF}.l{background:#F8EAE5}.w{background:#F8F4F2}.dg{background:#163A43}
.ring{position:absolute;border-radius:50%%;border:70px solid rgba(241,214,207,.08)}
.ringd{position:absolute;border-radius:50%%;border:70px solid rgba(31,78,90,.06)}
.tag{position:absolute;left:80px;top:80px;background:#F8F4F2;color:#1F4E5A;font-weight:600;font-size:28px;padding:12px 28px;border-radius:40px;z-index:5;letter-spacing:.2px}
.l .tag,.y .tag,.w .tag{background:#1F4E5A;color:#F8F4F2}
.tagy{background:#DFA190!important;color:#163A43!important}.tagr{background:#E8559A;color:#fff}
.h{position:absolute;left:80px;color:#F8F4F2;font-family:F,Georgia,serif;font-weight:500;line-height:1.06;letter-spacing:-1.5px;z-index:3}
.h span{color:#DFA190}
.dk{color:#1F4E5A}.dk span{color:#A3553B}
.p{position:absolute;left:80px;font-weight:600;line-height:1.4;z-index:3}
.num{position:absolute;left:80px;font-family:F,Georgia,serif;font-weight:500;color:#DFA190;line-height:.8;letter-spacing:-6px;z-index:3}
.badge{position:absolute;background:#F1D6CF;border-radius:36px;color:#163A43;box-shadow:0 14px 36px rgba(22,58,67,.18);z-index:4}
.cta{position:absolute;left:80px;z-index:4;background:#F8F4F2;color:#1F4E5A;font-weight:700;font-size:38px;padding:24px 44px;border-radius:60px;box-shadow:0 14px 36px rgba(22,58,67,.25)}
.cta small{display:block;font-weight:500;font-size:23px;color:#A3553B}
.ctag{background:#1F4E5A;color:#F8F4F2}.ctag small{color:#F1D6CF}
.img{position:absolute;z-index:2}
.foot{position:absolute;left:0;bottom:0;width:100%%;height:130px;background:#F8F4F2;display:flex;align-items:center;justify-content:space-between;padding:0 80px;z-index:5;border-top:6px solid #DFA190}
.foot img{height:52px}
.foot .t{text-align:right;color:#1F4E5A;font-weight:600;font-size:26px;line-height:1.3}
.foot .t span{display:block;font-weight:400;font-size:19px;color:#56636A}
.pg{position:absolute;right:80px;top:92px;font-weight:600;font-size:26px;z-index:5}
.swipe{position:absolute;left:80px;bottom:170px;font-weight:600;font-size:30px;z-index:5}
.card{position:absolute;left:80px;right:80px;background:#FFFFFF;border-radius:36px;padding:44px 50px;z-index:3;box-shadow:0 14px 36px rgba(22,58,67,.12)}
.card h3{font-family:F,Georgia,serif;font-size:56px;font-weight:500;color:#1F4E5A;letter-spacing:-1px;line-height:1.08}
.card p{font-size:32px;font-weight:400;color:#26323A;line-height:1.4;margin-top:16px}
.card .k{display:inline-block;background:#F8EAE5;color:#A3553B;font-weight:600;font-size:24px;padding:6px 18px;border-radius:20px;margin-bottom:18px}
.pill{display:inline-block;background:#F8F4F2;color:#1F4E5A;font-weight:600;font-size:30px;padding:14px 26px;border-radius:40px;margin:0 12px 16px 0;box-shadow:0 8px 20px rgba(22,58,67,.12)}
.mv{display:inline-block;font-weight:700;font-size:30px;padding:8px 22px;border-radius:30px;margin-bottom:18px}
.mito{background:#1F4E5A;color:#F8F4F2}.verd{background:#DFA190;color:#163A43}
"""

DISC = '*em relação ao preço particular de tabela'
INFO = 'Conteúdo informativo. Siga sempre a orientação do seu médico.'


def foot(text=DISC):
    return f'<div class="foot"><img src="{A}/logo.png"><div class="t">doutoragenda.com<span>{text}</span></div></div>'


SIMBOLO = ('<svg viewBox="0 0 100 100"><circle cx="43" cy="59" r="17" fill="none" stroke="currentColor" stroke-width="11"/>'
           '<rect x="55" y="21" width="11" height="55" rx="5.5" fill="currentColor"/><circle cx="43" cy="59" r="6.5" fill="currentColor"/></svg>')


def marca(style):
    """Símbolo "d" da marca como grafismo (no lugar do antigo mascote). Use só height na posição.
    A opacidade fica no elemento interno para não ser anulada pelas animações dos reels."""
    import re
    style = re.sub(r'transform:\s*scaleX\(-1\);?', '', style)   # nunca espelhar o símbolo
    svg = SIMBOLO.replace('<svg ', "<svg style='width:100%;height:100%' ")
    return f'<div class="img" style="aspect-ratio:1;{style}"><div style="width:100%;height:100%;color:#DFA190;opacity:.22">{svg}</div></div>'


def mascot(name, style):
    """DESCONTINUADO (03/12/2026): a marca não usa mais mascote. Mantido para as semanas antigas renderizarem;
    devolve o grafismo da marca na mesma posição. Em semanas novas use marca(style) ou foto da embaixadora."""
    return marca(style)


def helo(style, legenda=True):
    """Foto da embaixadora Helô Sandoval (assets/helo.webp). Use com parcimônia: no máximo 1 arte por semana."""
    cap = ('<div style="position:absolute;left:24px;bottom:24px;background:#F8F4F2;color:#1F4E5A;font-size:20px;'
           'font-weight:600;padding:8px 18px;border-radius:30px">Helô Sandoval, embaixadora Doutor Agenda</div>') if legenda else ''
    return (f'<div class="img" style="border-radius:36px;overflow:hidden;box-shadow:0 14px 36px rgba(22,58,67,.25);{style}">'
            f'<img src="{A}/helo.webp" style="width:100%;height:100%;object-fit:cover;object-position:50% 22%">{cap}</div>')


def chat(bubbles, style):
    """bubbles: lista de (lado, texto) com lado 'in' (cliente) ou 'out' (Doutor Agenda)."""
    h = ''
    for side, t in bubbles:
        if side == 'in':
            h += f'<div style="background:#E8F5E8;border-radius:22px 22px 22px 6px;padding:14px 18px;font-size:21px;color:#1f4d2e;font-weight:600;margin-bottom:14px">{t}</div>'
        else:
            h += f'<div style="background:#009632;border-radius:22px 22px 6px 22px;padding:14px 18px;font-size:21px;color:#fff;font-weight:600;margin:0 0 14px 28px">{t}</div>'
    return f'<div class="img" style="z-index:3;{style}">{h}</div>'


def tema(html):
    """Converte qualquer resto da identidade antiga (cores verdes/amarelas, sombra dura, mascote) para a nova."""
    import re
    html = re.sub(r'#[0-9A-Fa-f]{6}\b', lambda m: TRANS.get(m.group(0).lower(), m.group(0)), html)
    html = re.sub(r'rgba\(0,\s*100,\s*43', 'rgba(22,58,67', html)
    html = html.replace('scaleX(-1)', 'scaleX(1)')   # o único uso era espelhar o mascote
    # títulos inline em Poppins 900 → Fraunces (fonte de títulos da marca); 800 → 700
    html = html.replace('font-weight:900', 'font-family:F,Georgia,serif;font-weight:500').replace('font-weight:800', 'font-weight:700')
    html = re.sub(r'letter-spacing:-[4-8]px', 'letter-spacing:-2px', html)
    html = re.sub(r'box-shadow:0 (\d+)px 0 #[0-9A-Fa-f]{6}', 'box-shadow:' + SOMBRA, html)
    # mascote inline (<img ... src=".../masc_*.png" style="...">) → grafismo da marca na mesma posição
    html = re.sub(r'<img([^>]*?)src="[^"]*/(?:masc_[a-z]+|mao_celular)\.png"([^>]*?)style="([^"]*)"[^>]*>',
                  lambda m: marca(m.group(3)), html)
    html = re.sub(r'<img([^>]*?)style="([^"]*)"([^>]*?)src="[^"]*/(?:masc_[a-z]+|mao_celular)\.png"[^>]*>',
                  lambda m: marca(m.group(2)), html)
    return html


def checar_texto(name, html):
    """Avisa (não bloqueia) quando o texto visível usa palavra proibida pelo posicionamento."""
    import re
    txt = re.sub(r'<style.*?</style>|<script.*?</script>|<[^>]+>', ' ', html, flags=re.S).lower()
    achou = [w for w in PROIBIDO if re.search(r'\b' + re.escape(w) + r'\b', txt)]
    if achou:
        print(f'⚠️  {name}: texto fora do posicionamento → {", ".join(achou)}')


def _write(name, html):
    html = tema(html)
    checar_texto(name, html)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, name + '.html'), 'w').write(html)


def page(name, body, bg='g', css='', w=1080, h=1350):
    """Arte estática de feed (1080x1350)."""
    _write(name, f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS % dict(w=w, h=h)}{css}</style></head>'
                 f'<body data-w="{w}" data-h="{h}"><div class="c {bg}">{body}</div></body></html>')


# ---------------- Motion (reels 1080x1920, sem áudio) ----------------
_kf = []
_n = [0]


def scene(t0, t1, total, fade=0.35):
    """CSS de animação: elemento visível entre t0 e t1 (segundos)."""
    _n[0] += 1; nm = f's{_n[0]}'
    p = lambda t: max(0, min(100, t / total * 100))
    end = 0 if t1 < total else 1
    _kf.append(f"@keyframes {nm}{{0%{{opacity:0}}{p(t0):.2f}%{{opacity:0}}{p(t0+fade):.2f}%{{opacity:1}}"
               f"{p(t1-fade):.2f}%{{opacity:1}}{p(t1):.2f}%{{opacity:{end}}}100%{{opacity:{end}}}}}")
    return f"animation:{nm} {total}s linear both"


def move(t0, dur, total, frm, to='none', ease='cubic-bezier(.2,.9,.3,1.25)'):
    """CSS de entrada: de transform `frm` para `to`, com fade-in."""
    _n[0] += 1; nm = f'm{_n[0]}'
    p = lambda t: max(0, min(100, t / total * 100))
    _kf.append(f"@keyframes {nm}{{0%{{transform:{frm};opacity:0}}{p(t0):.2f}%{{transform:{frm};opacity:0;animation-timing-function:{ease}}}"
               f"{p(t0+dur*0.4):.2f}%{{opacity:1}}{p(t0+dur):.2f}%{{transform:{to};opacity:1}}100%{{transform:{to};opacity:1}}}}")
    return f"animation:{nm} {total}s linear both"


def reel(name, total, body, bg='g'):
    """Reels 1080x1920. `body` deve usar scene()/move() gerados ANTES desta chamada."""
    css = CSS % dict(w=1080, h=1920) + '.foot{height:200px}.foot img{height:110px}.foot .t{font-size:34px}.foot .t span{font-size:22px}'
    _write(name, f'<!doctype html><html><head><meta charset="utf-8"><style>{css}{"".join(_kf)}</style></head>'
                 f'<body data-w="1080" data-h="1920" data-total="{total}"><div class="c {bg}">{body}</div>'
                 f'<script>window.TOTAL={total}</script></body></html>')
    _kf.clear()
