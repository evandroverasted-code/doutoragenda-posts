"""Semana 07 a 13/12/2026 — Dezembro Laranja: 4 sinais do câncer de pele (seg), mito ou verdade: "rosto de
ferritina" e exames de ferro (qua), Reels Covid em alta antes das festas (sex)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from lib import *

SW = '<div class="swipe" style="color:#FFCD00">Arraste para o lado →</div>'
LAR = '#F07D1E'   # Dezembro Laranja: só em detalhe (tag)
TAGL = f'<div class="tag" style="background:{LAR}">Dezembro Laranja</div>'

# ============ P1 — SEG 07 — Carrossel Dezembro Laranja: 4 sinais do câncer de pele (6) ============
page('p1_1', f'''<div class="ring" style="width:900px;height:900px;right:-330px;top:300px"></div>
{TAGL}<div class="pg" style="color:#fff">1/6</div>
<div class="h" style="top:190px;font-size:80px;width:740px">Câncer de pele: <span>o mais comum no Brasil.</span></div>
<div class="p" style="top:620px;font-size:34px;color:#fff;width:460px;font-weight:400">Segundo o Inca. 4 sinais na pele que merecem um olhar do dermatologista.</div>
{mascot('masc_apresenta','right:-200px;bottom:130px;height:700px')}{SW}{foot(INFO)}''')
itens = [
 ('Sinal 1', 'Pinta que muda', 'Mudou de tamanho, formato ou cor? Mostre ao dermatologista.'),
 ('Sinal 2', 'Ferida que não cicatriza', 'Machucado que não fecha depois de semanas merece avaliação.'),
 ('Sinal 3', 'Mancha que descama', 'Mancha áspera, que descasca e volta, também entra na lista.'),
 ('Sinal 4', 'Lesão que sangra', 'Pinta ou caroço que sangra sem motivo: procure o médico.'),
]
for i, (k, t, d) in enumerate(itens, start=2):
    page(f'p1_{i}', f'''<div class="ringd" style="width:800px;height:800px;right:-300px;top:-200px"></div>
{TAGL}<div class="pg" style="color:#00642B">{i}/6</div>
<div class="card" style="top:190px"><div class="k" style="background:#FDEBDC;color:#B5560B">{k}</div><h3 style="font-size:{72 if len(t) < 18 else 58}px">{t}</h3><p style="font-size:34px">{d}</p></div>
{mascot('masc_aponta','right:60px;bottom:130px;height:480px;transform:scaleX(-1)')}
<div class="p" style="bottom:200px;top:auto;font-size:32px;color:#00642B;width:560px">Dermatologista com preço justo?<br><b style="color:#009632;font-weight:800">Agende pelo WhatsApp</b></div>
{foot(INFO)}''', bg='l')
page('p1_6', f'''<div class="ring" style="width:900px;height:900px;right:-330px;top:300px"></div>
<div class="pg" style="color:#fff">6/6</div>
<div class="h" style="top:150px;font-size:80px;width:760px">Verão chegando: <span>olhe a sua pele.</span></div>
<div class="p" style="top:420px;font-size:34px;color:#fff;width:520px;font-weight:400">Protetor todo dia, chapéu e sombra nas horas de sol forte. E consulta particular com dermatologista em Londrina, com <b style="color:#FFCD00">preço justo</b>.</div>
{mascot('masc_joinha','right:-170px;bottom:130px;height:620px')}
<div class="cta" style="bottom:200px">Agende pelo WhatsApp<small>dermatologista particular</small></div>{foot()}''')

# ============ P2 — QUA 09 — Carrossel Mito ou verdade: "rosto de ferritina" (6) ============
page('p2_1', f'''<div class="ring" style="width:900px;height:900px;right:-330px;top:300px"></div>
<div class="tag tagy">Mito ou verdade?</div><div class="pg" style="color:#fff">1/6</div>
<div class="h" style="top:190px;font-size:80px;width:740px">"Rosto de ferritina": <span>dá para ver falta de ferro no espelho?</span></div>
<div class="p" style="top:700px;font-size:36px;color:#fff;width:460px;font-weight:400">4 dúvidas da trend que viralizou.</div>
{mascot('masc_prancheta','right:-170px;bottom:130px;height:700px')}{SW}{foot(INFO)}''')
mv = [('MITO', 'mito', 'Olheira confirma falta de ferro', 'Olheiras, palidez e queda de cabelo têm muitas causas: sono, estresse e até a luz da foto.'),
      ('VERDADE', 'verd', 'Ferritina mede o estoque', 'A ferritina mostra as reservas de ferro e pode baixar antes da hemoglobina.'),
      ('VERDADE', 'verd', 'Falta de ferro sem anemia', 'É possível ter o estoque baixo com o hemograma ainda normal. Quem avalia é o médico.'),
      ('MITO', 'mito', 'Ferro por conta própria não faz mal', 'Tomar sem orientação pode atrasar o diagnóstico e causar efeitos indesejados.')]
for i, (lab, cls, t, d) in enumerate(mv, start=2):
    page(f'p2_{i}', f'''<div class="ringd" style="width:800px;height:800px;right:-300px;top:-200px"></div>
<div class="tag tagy">Mito ou verdade?</div><div class="pg" style="color:#00642B">{i}/6</div>
<div class="card" style="top:190px"><div class="mv {cls}">{lab}</div><h3 style="font-size:{68 if len(t) < 24 else 54}px">{t}</h3><p style="font-size:34px">{d}</p></div>
{mascot('masc_aponta','right:60px;bottom:130px;height:480px;transform:scaleX(-1)')}
<div class="p" style="bottom:200px;top:auto;font-size:32px;color:#00642B;width:560px">Exames com até 50% de desconto*<br><b style="color:#009632;font-weight:800">Orçamento grátis no WhatsApp</b></div>
{foot()}''', bg='l')
page('p2_6', f'''<div class="ring" style="width:900px;height:900px;right:-330px;top:300px"></div>
<div class="pg" style="color:#fff">6/6</div>
<div class="h" style="top:150px;font-size:80px;width:760px">Hemograma e ferritina <span>com preço justo.</span></div>
<div class="p" style="top:470px;font-size:34px;color:#fff;width:520px;font-weight:400">Em Londrina, com <b style="color:#FFCD00">até 50% de desconto*</b>. Mande o pedido médico no WhatsApp.</div>
{mascot('masc_joinha','right:-170px;bottom:130px;height:620px')}
<div class="cta" style="bottom:200px">Peça seu orçamento<small>grátis pelo WhatsApp</small></div>{foot()}''')

# ============ R3 — SEX 11 noite — Reels Covid em alta antes das festas (13s) ============
T = 13
b = ['<div class="ring" style="width:1100px;height:1100px;right:-450px;top:500px"></div>']
b.append(f'''<div style="position:absolute;left:80px;top:280px;width:920px;{scene(0.1,3.0,T)}">
 <div style="color:#FFCD00;font-weight:800;font-size:60px;{move(0.1,.6,T,'translateY(50px)')}">Antes das festas:</div>
 <div style="color:#fff;font-weight:900;font-size:112px;line-height:.98;letter-spacing:-4px;margin-top:14px;width:820px;{move(0.4,.7,T,'translateY(80px)')}">Covid voltou a subir.</div>
 <div style="color:#fff;font-weight:700;font-size:52px;line-height:1.15;width:600px;margin-top:30px;{move(1.0,.6,T,'translateY(40px)')}">Casos mais que triplicaram em um mês.</div>
 <div style="color:#B8D8B0;font-weight:600;font-size:32px;margin-top:30px;width:620px;{move(1.4,.5,T,'translateY(30px)')}">Infectologista da SBPC/ML, 27/11/2026</div></div>
<img style="position:absolute;right:-220px;bottom:200px;height:780px;{scene(0.5,3.0,T)}" src="{A}/masc_apresenta.png">''')
passos = [('1', 'Com sintomas?', 'Evite a festa. Se precisar sair, use máscara.', 'l', 'masc_aponta'),
          ('2', 'Faça o teste', 'Teste rápido nos primeiros dias. Depois, o médico pode pedir o RT-PCR.', 'y', 'masc_prancheta'),
          ('3', 'Piorou?', 'Idosos e quem tem diabetes ou pressão alta: procure o médico.', 'g', 'masc_joinha')]
for i, (n, t, d, bg, im) in enumerate(passos):
    t0 = 3.0 + i * 2.4; t1 = t0 + 2.4
    bgc = {'l': '#E8F5E8', 'y': '#FFCD00', 'g': '#009632'}[bg]
    fc = '#fff' if bg == 'g' else '#00642B'
    nc = '#FFCD00' if bg == 'g' else '#009632'
    fl = im == 'masc_aponta'
    b.append(f'''<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:{bgc};{scene(t0,t1,T,.25)}">
 <div style="position:absolute;left:80px;top:220px;color:{nc};font-weight:900;font-size:420px;line-height:.8;letter-spacing:-12px;transform-origin:left top;{move(t0+.05,.6,T,'scale(.2)','scale(1)')}">{n}</div>
 <div style="position:absolute;left:80px;top:640px;width:900px;color:{fc}">
  <div style="font-weight:900;font-size:{84 if len(t) >= 16 else 100}px;line-height:1.02;letter-spacing:-3px;{move(t0+.3,.6,T,'translateY(70px)')}">{t}</div>
  <div style="width:580px;margin-top:36px;font-weight:600;font-size:46px;line-height:1.3;{move(t0+.5,.6,T,'translateY(50px)')}">{d}</div>
 </div>
 <img style="position:absolute;right:{0 if fl else -110}px;bottom:120px;height:{700 if fl else 680}px;{'transform:scaleX(-1);' if fl else ''}{move(t0+.2,.7,T,'translateX(700px)' + (' scaleX(-1)' if fl else ''), 'scaleX(-1)' if fl else 'none')}" src="{A}/{im}.png">
</div>''')
b.append(f'''<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#E8F5E8;{scene(10.2,T,T,.3)}">
 <div style="position:absolute;left:80px;top:240px;color:#00642B;font-weight:900;font-size:104px;line-height:1;letter-spacing:-4px;{move(10.3,.6,T,'translateY(80px)')}">Gripou e<br><span style="color:#009632">não melhora?</span></div>
 <div style="position:absolute;left:80px;top:540px;width:600px;color:#00642B;font-weight:600;font-size:46px;line-height:1.3;{move(10.6,.6,T,'translateY(50px)')}">Consulta particular e exames em Londrina, com preço justo.</div>
 <div style="position:absolute;left:80px;top:860px;background:#009632;color:#fff;font-weight:800;font-size:56px;padding:34px 56px;border-radius:80px;box-shadow:0 14px 0 #00642B;z-index:5;{move(10.9,.6,T,'scale(0)','scale(1)')}">Chame no WhatsApp</div>
 <div style="position:absolute;left:80px;top:1030px;color:#00642B;font-weight:600;font-size:40px;{scene(11.2,T,T)}">(43) 98829-7260 · link na bio</div>
 <img style="position:absolute;right:20px;bottom:220px;height:800px;{move(10.5,.7,T,'translateX(600px)')}" src="{A}/masc_celular.png">
 {foot(INFO)}
</div>''')
reel('r3', T, '\n'.join(b))
print('ok')
