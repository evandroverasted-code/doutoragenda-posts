"""Semana 28/12/2026 a 03/01/2027 — Janeiro Branco: 5 sinais de que a mente pede cuidado (seg), mito ou verdade:
exames de dengue (qua), Reels de Ano Novo: meta de saúde de 2027 que sai do papel — 3 passos (sex 01/01)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from lib import *

SW = '<div class="swipe" style="color:#DFA190">Arraste para o lado →</div>'
TAGJ = '<div class="tag tagy">Janeiro Branco</div>'

# ============ P1 — SEG 28 — Carrossel Janeiro Branco (7) ============
page('p1_1', f'''<div class="ring" style="width:900px;height:900px;right:-330px;top:300px"></div>
{TAGJ}<div class="pg" style="color:#F1D6CF">1/7</div>
<div class="h" style="top:190px;font-size:82px;width:840px">Janeiro Branco: <span>5 sinais de que a mente pede cuidado.</span></div>
<div class="p" style="top:700px;font-size:34px;color:#F1D6CF;width:560px;font-weight:400">Mais de 1 bilhão de pessoas vivem com alguma condição de saúde mental no mundo (OMS).</div>
{marca('right:-60px;bottom:170px;height:420px')}{SW}{foot(INFO)}''')
itens = [
 ('Sinal 1', 'Sono bagunçado', 'Dificuldade para dormir ou vontade de dormir o tempo todo.'),
 ('Sinal 2', 'Sem vontade de nada', 'Perdeu o prazer no que antes gostava de fazer.'),
 ('Sinal 3', 'Cabeça que não foca', 'Falta de concentração e de memória no dia a dia.'),
 ('Sinal 4', 'Irritação fora do normal', 'Pouca paciência com tudo e com todos, sem um motivo claro.'),
 ('Sinal 5', 'Vontade de se isolar', 'Fugir dos encontros com a família e os amigos.'),
]
for i, (k, t, d) in enumerate(itens, start=2):
    page(f'p1_{i}', f'''<div class="ringd" style="width:800px;height:800px;right:-300px;top:-200px"></div>
<div class="tag">Janeiro Branco</div><div class="pg" style="color:#1F4E5A">{i}/7</div>
<div class="card" style="top:240px;padding:56px 56px"><div class="k" style="font-size:28px">{k}</div><h3 style="font-size:{84 if len(t) < 20 else 70}px">{t}</h3><p style="font-size:40px;margin-top:24px">{d}</p></div>
{marca('right:70px;bottom:170px;height:300px')}
<div class="p" style="bottom:200px;top:auto;font-size:32px;color:#1F4E5A;width:620px">Consulta particular com preço justo?<br><b style="color:#A3553B;font-weight:700">Agende pelo WhatsApp</b></div>
{foot(INFO)}''', bg='l')
page('p1_7', f'''<div class="ring" style="width:900px;height:900px;right:-330px;top:300px"></div>
<div class="pg" style="color:#F1D6CF">7/7</div>
<div class="h" style="top:150px;font-size:80px;width:820px">Pedir ajuda <span>é cuidado.</span></div>
<div class="p" style="top:380px;font-size:34px;color:#F8F4F2;width:600px;font-weight:400">Os sinais duram semanas e atrapalham a rotina? Converse com um profissional. Em crise, ligue 188 (CVV), 24 horas.</div>
{marca('right:-40px;bottom:170px;height:400px')}
<div class="cta" style="bottom:210px">Agende pelo WhatsApp<small>especialistas em Londrina, sem burocracia</small></div>{foot(INFO)}''')

# ============ P2 — QUA 30 — Carrossel Mito ou verdade: exames de dengue (6) ============
page('p2_1', f'''<div class="ring" style="width:900px;height:900px;right:-330px;top:300px"></div>
<div class="tag tagy">Mito ou verdade?</div><div class="pg" style="color:#F1D6CF">1/6</div>
<div class="h" style="top:190px;font-size:84px;width:820px">Dengue e exames: <span>4 dúvidas.</span></div>
<div class="p" style="top:560px;font-size:34px;color:#F1D6CF;width:560px;font-weight:400">A regional de Londrina lidera os casos confirmados no Paraná em 2026 (Sesa). E o verão está só começando.</div>
{marca('right:-60px;bottom:170px;height:420px')}{SW}{foot(INFO)}''')
mv = [('VERDADE', 'verd', 'O NS1 é para os primeiros dias', 'O teste NS1 é indicado até o 5º dia de sintomas, segundo a Anvisa.'),
      ('MITO', 'mito', 'A sorologia já mostra no 1º dia', 'Em geral, a sorologia (IgM/IgG) é feita a partir do 6º dia de sintomas.'),
      ('MITO', 'mito', 'Quem já teve não pega de novo', 'São 4 tipos de vírus: dá para ter dengue até 4 vezes na vida (Ministério da Saúde).'),
      ('VERDADE', 'verd', 'Febre alta pede avaliação', 'Procure um médico e evite remédio por conta própria. Dor forte na barriga ou vômitos que não param: atendimento na hora.')]
for i, (lab, cls, t, d) in enumerate(mv, start=2):
    page(f'p2_{i}', f'''<div class="ringd" style="width:800px;height:800px;right:-300px;top:-200px"></div>
<div class="tag tagy">Mito ou verdade?</div><div class="pg" style="color:#1F4E5A">{i}/6</div>
<div class="card" style="top:240px;padding:56px 56px"><div class="mv {cls}">{lab}</div><h3 style="font-size:{80 if len(t) < 24 else 66}px">{t}</h3><p style="font-size:{40 if len(d) < 100 else 36}px;margin-top:24px">{d}</p></div>
{marca('right:70px;bottom:170px;height:300px')}
<div class="p" style="bottom:200px;top:auto;font-size:32px;color:#1F4E5A;width:620px">Exames com até 50% de desconto*<br><b style="color:#A3553B;font-weight:700">Orçamento grátis no WhatsApp</b></div>
{foot()}''', bg='l')
page('p2_6', f'''<div class="pg" style="color:#1F4E5A">6/6</div>
<div class="h dk" style="top:110px;font-size:70px;width:900px">Tem o pedido médico? <span>Faça sem demora.</span></div>
{helo('left:80px;top:300px;width:520px;height:650px')}
<div class="p" style="left:640px;top:330px;width:370px;font-size:32px;color:#1F4E5A;font-weight:400">Exames nos melhores laboratórios de Londrina, com <b style="color:#A3553B;font-weight:700">até 50% de desconto*</b>. Mande a foto do pedido.</div>
<div class="cta ctag" style="left:80px;top:990px">Peça seu orçamento<small>grátis pelo WhatsApp</small></div>{foot()}''', bg='y')

# ============ R3 — SEX 01/01 noite — Reels Ano Novo: meta de saúde de 2027 (13s) ============
T = 13
b = ['<div class="ring" style="width:1100px;height:1100px;right:-450px;top:500px"></div>']
b.append(f'''<div style="position:absolute;left:80px;top:280px;width:920px;{scene(0.1,3.0,T)}">
 <div style="color:#DFA190;font-weight:700;font-size:56px;{move(0.1,.6,T,'translateY(50px)')}">Feliz 2027!</div>
 <div style="color:#F8F4F2;font-family:F,Georgia,serif;font-weight:500;font-size:104px;line-height:1.02;letter-spacing:-2px;margin-top:14px;width:900px;{move(0.4,.7,T,'translateY(80px)')}">A meta de saúde que sai do papel.</div>
 <div style="color:#F1D6CF;font-weight:600;font-size:50px;line-height:1.2;width:640px;margin-top:34px;{move(1.0,.6,T,'translateY(40px)')}">3 passos para começar em janeiro.</div></div>
{marca('right:-80px;bottom:260px;height:420px;' + scene(0.5,3.0,T))}''')
passos = [('1', 'Consulta de rotina', 'Comece com um clínico geral, que olha a sua saúde como um todo.', 'l', ''),
          ('2', 'Exames do pedido', 'Com o pedido médico, exames com até 50% de desconto*.', 'y', DISC + '.'),
          ('3', 'Corpo em movimento', 'A OMS recomenda de 150 a 300 minutos de atividade por semana.', 'g', '')]
for i, (n, t, d, bg, nota) in enumerate(passos):
    t0 = 3.0 + i * 2.4; t1 = t0 + 2.4
    bgc = {'l': '#F8EAE5', 'y': '#F1D6CF', 'g': '#1F4E5A'}[bg]
    fc = '#F8F4F2' if bg == 'g' else '#1F4E5A'
    nc = '#DFA190' if bg == 'g' else '#A3553B'
    nota_html = f'<div style="margin-top:28px;font-weight:400;font-size:30px;opacity:.85">{nota}</div>' if nota else ''
    b.append(f'''<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:{bgc};{scene(t0,t1,T,.25)}">
 <div style="position:absolute;left:80px;top:220px;color:{nc};font-family:F,Georgia,serif;font-weight:500;font-size:420px;line-height:.8;transform-origin:left top;{move(t0+.05,.6,T,'scale(.2)','scale(1)')}">{n}</div>
 <div style="position:absolute;left:80px;top:640px;width:900px;color:{fc}">
  <div style="font-family:F,Georgia,serif;font-weight:500;font-size:{84 if len(t) >= 16 else 100}px;line-height:1.04;letter-spacing:-2px;{move(t0+.3,.6,T,'translateY(70px)')}">{t}</div>
  <div style="width:640px;margin-top:36px;font-weight:600;font-size:46px;line-height:1.3;{move(t0+.5,.6,T,'translateY(50px)')}">{d}</div>
  {nota_html}
 </div>
 {marca('right:60px;bottom:220px;height:340px;' + move(t0+.2,.7,T,'translateX(500px)'))}
</div>''')
b.append(f'''<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#F8EAE5;{scene(10.2,T,T,.3)}">
 <div style="position:absolute;left:80px;top:240px;color:#1F4E5A;font-family:F,Georgia,serif;font-weight:500;font-size:100px;line-height:1.04;letter-spacing:-2px;{move(10.3,.6,T,'translateY(80px)')}">2027 com saúde,<br><span style="color:#A3553B">sem burocracia.</span></div>
 <div style="position:absolute;left:80px;top:540px;width:720px;color:#1F4E5A;font-weight:600;font-size:46px;line-height:1.3;{move(10.6,.6,T,'translateY(50px)')}">Consulta particular e exames em Londrina, com preço justo.</div>
 <div style="position:absolute;left:80px;top:900px;background:#1F4E5A;color:#F8F4F2;font-weight:700;font-size:56px;padding:34px 56px;border-radius:80px;box-shadow:0 14px 36px rgba(22,58,67,.25);z-index:5;{move(10.9,.6,T,'scale(0)','scale(1)')}">Chame no WhatsApp</div>
 <div style="position:absolute;left:80px;top:1070px;color:#1F4E5A;font-weight:600;font-size:40px;{scene(11.2,T,T)}">(43) 98829-7260 · link na bio</div>
 {marca('right:60px;bottom:300px;height:380px;' + move(10.5,.7,T,'translateX(600px)'))}
 {foot(INFO)}
</div>''')
reel('r3', T, '\n'.join(b))
print('ok')
