"""Semana 14 a 20/12/2026 — Calor de verão: 5 sinais de alerta (seg), mito ou verdade: check-up de fim de ano (qua),
Reels: Anvisa aprova a 1ª caneta emagrecedora fabricada no Brasil — 3 cuidados (sex)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from lib import *

SW = '<div class="swipe" style="color:#DFA190">Arraste para o lado →</div>'
TAGV = '<div class="tag tagy">Verão em Londrina</div>'

# ============ P1 — SEG 14 — Carrossel calor: 5 sinais de alerta (7) ============
page('p1_1', f'''<div class="ring" style="width:900px;height:900px;right:-330px;top:300px"></div>
{TAGV}<div class="pg" style="color:#F1D6CF">1/7</div>
<div class="h" style="top:190px;font-size:84px;width:800px">Calor forte chegando: <span>5 sinais de alerta.</span></div>
<div class="p" style="top:620px;font-size:34px;color:#F1D6CF;width:560px;font-weight:400">O Simepar prevê a segunda quinzena de dezembro mais quente e com mais sol no Paraná.</div>
{marca('right:-60px;bottom:170px;height:460px')}{SW}{foot(INFO)}''')
itens = [
 ('Sinal 1', 'Tontura e fraqueza', 'Sentiu o corpo "sem força" no calor? Pare, procure sombra e beba água.'),
 ('Sinal 2', 'Dor de cabeça e náusea', 'Podem ser sinais de que o corpo não está dando conta do calor.'),
 ('Sinal 3', 'Suor demais e cãibras', 'Perder muito líquido e sais pede pausa, sombra e hidratação.'),
 ('Sinal 4', 'Confusão ou desmaio', 'É emergência: ligue 192 (Samu) e leve a pessoa para um lugar fresco.'),
 ('Atenção', 'Quem precisa de mais cuidado', 'Idosos, crianças, gestantes e quem tem diabetes, problemas no coração ou nos rins.'),
]
for i, (k, t, d) in enumerate(itens, start=2):
    page(f'p1_{i}', f'''<div class="ringd" style="width:800px;height:800px;right:-300px;top:-200px"></div>
<div class="tag">Verão em Londrina</div><div class="pg" style="color:#1F4E5A">{i}/7</div>
<div class="card" style="top:240px;padding:56px 56px"><div class="k" style="font-size:28px">{k}</div><h3 style="font-size:{84 if len(t) < 20 else 70}px">{t}</h3><p style="font-size:40px;margin-top:24px">{d}</p></div>
{marca('right:70px;bottom:170px;height:300px')}
<div class="p" style="bottom:200px;top:auto;font-size:32px;color:#1F4E5A;width:620px">Consulta particular com preço justo?<br><b style="color:#A3553B;font-weight:700">Agende pelo WhatsApp</b></div>
{foot(INFO)}''', bg='l')
page('p1_7', f'''<div class="ring" style="width:900px;height:900px;right:-330px;top:300px"></div>
<div class="pg" style="color:#F1D6CF">7/7</div>
<div class="h" style="top:150px;font-size:80px;width:800px">No calor, <span>cuide antes.</span></div>
<div class="p" style="top:380px;font-size:34px;color:#F8F4F2;width:600px;font-weight:400">Água ao longo do dia, roupa leve e sol forte só fora do horário de pico. Tem pressão alta, diabetes ou toma remédio contínuo? Converse com o seu médico sobre o verão.</div>
{marca('right:-40px;bottom:170px;height:420px')}
<div class="cta" style="bottom:210px">Agende pelo WhatsApp<small>clínico geral e especialistas em Londrina</small></div>{foot()}''')

# ============ P2 — QUA 16 — Carrossel Mito ou verdade: check-up de fim de ano (6) ============
page('p2_1', f'''<div class="ring" style="width:900px;height:900px;right:-330px;top:300px"></div>
<div class="tag tagy">Mito ou verdade?</div><div class="pg" style="color:#F1D6CF">1/6</div>
<div class="h" style="top:190px;font-size:84px;width:800px">Check-up de fim de ano: <span>4 dúvidas.</span></div>
<div class="p" style="top:560px;font-size:36px;color:#F1D6CF;width:540px;font-weight:400">Feche 2026 sabendo como está a sua saúde.</div>
{marca('right:-60px;bottom:170px;height:460px')}{SW}{foot()}''')
mv = [('MITO', 'mito', 'Todo mundo faz os mesmos exames', 'Quem define os exames é o médico, pela sua idade, histórico e hábitos.'),
      ('VERDADE', 'verd', 'Alguns exames aparecem muito', 'Hemograma, glicemia, colesterol, triglicerídeos e tireoide costumam entrar no check-up.'),
      ('MITO', 'mito', 'Se estou bem, não preciso', 'Colesterol alto e glicose alterada muitas vezes não dão sintomas no começo.'),
      ('VERDADE', 'verd', 'Dá para comparar antes', 'Com o pedido médico em mãos, você vê o valor dos exames antes de decidir.')]
for i, (lab, cls, t, d) in enumerate(mv, start=2):
    page(f'p2_{i}', f'''<div class="ringd" style="width:800px;height:800px;right:-300px;top:-200px"></div>
<div class="tag tagy">Mito ou verdade?</div><div class="pg" style="color:#1F4E5A">{i}/6</div>
<div class="card" style="top:240px;padding:56px 56px"><div class="mv {cls}">{lab}</div><h3 style="font-size:{80 if len(t) < 24 else 68}px">{t}</h3><p style="font-size:40px;margin-top:24px">{d}</p></div>
{marca('right:70px;bottom:170px;height:300px')}
<div class="p" style="bottom:200px;top:auto;font-size:32px;color:#1F4E5A;width:620px">Exames com até 50% de desconto*<br><b style="color:#A3553B;font-weight:700">Orçamento grátis no WhatsApp</b></div>
{foot()}''', bg='l')
page('p2_6', f'''<div class="pg" style="color:#1F4E5A">6/6</div>
<div class="h dk" style="top:110px;font-size:70px;width:900px">Check-up em dia, <span>com preço justo.</span></div>
{helo('left:80px;top:300px;width:520px;height:650px')}
<div class="p" style="left:640px;top:330px;width:370px;font-size:32px;color:#1F4E5A;font-weight:400">Nos melhores laboratórios de Londrina, com <b style="color:#A3553B;font-weight:700">até 50% de desconto*</b>. Mande a foto do pedido médico.</div>
<div class="cta ctag" style="left:80px;top:990px">Peça seu orçamento<small>grátis pelo WhatsApp</small></div>{foot()}''', bg='y')

# ============ R3 — SEX 18 noite — Reels caneta emagrecedora nacional: 3 cuidados (13s) ============
T = 13
b = ['<div class="ring" style="width:1100px;height:1100px;right:-450px;top:500px"></div>']
b.append(f'''<div style="position:absolute;left:80px;top:280px;width:920px;{scene(0.1,3.0,T)}">
 <div style="color:#DFA190;font-weight:700;font-size:56px;{move(0.1,.6,T,'translateY(50px)')}">Anvisa aprovou:</div>
 <div style="color:#F8F4F2;font-family:F,Georgia,serif;font-weight:500;font-size:104px;line-height:1.02;letter-spacing:-2px;margin-top:14px;width:900px;{move(0.4,.7,T,'translateY(80px)')}">1ª caneta para emagrecer feita no Brasil.</div>
 <div style="color:#F1D6CF;font-weight:600;font-size:50px;line-height:1.2;width:640px;margin-top:34px;{move(1.0,.6,T,'translateY(40px)')}">Antes de pensar nela, 3 cuidados.</div>
 <div style="color:#F1D6CF;opacity:.8;font-weight:400;font-size:32px;margin-top:30px;width:640px;{move(1.4,.5,T,'translateY(30px)')}">Anvisa, 07/12/2026</div></div>
{marca('right:-80px;bottom:260px;height:420px;' + scene(0.5,3.0,T))}''')
passos = [('1', 'Não é para todo mundo', 'Quem indica é o médico, depois de avaliar você.', 'l'),
          ('2', 'Só com receita', 'Desde 2025, a farmácia retém a receita dessas canetas.', 'y'),
          ('3', 'Com acompanhamento', 'Consultas, exames, alimentação e atividade física.', 'g')]
for i, (n, t, d, bg) in enumerate(passos):
    t0 = 3.0 + i * 2.4; t1 = t0 + 2.4
    bgc = {'l': '#F8EAE5', 'y': '#F1D6CF', 'g': '#1F4E5A'}[bg]
    fc = '#F8F4F2' if bg == 'g' else '#1F4E5A'
    nc = '#DFA190' if bg == 'g' else '#A3553B'
    b.append(f'''<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:{bgc};{scene(t0,t1,T,.25)}">
 <div style="position:absolute;left:80px;top:220px;color:{nc};font-family:F,Georgia,serif;font-weight:500;font-size:420px;line-height:.8;transform-origin:left top;{move(t0+.05,.6,T,'scale(.2)','scale(1)')}">{n}</div>
 <div style="position:absolute;left:80px;top:640px;width:900px;color:{fc}">
  <div style="font-family:F,Georgia,serif;font-weight:500;font-size:{84 if len(t) >= 16 else 100}px;line-height:1.04;letter-spacing:-2px;{move(t0+.3,.6,T,'translateY(70px)')}">{t}</div>
  <div style="width:640px;margin-top:36px;font-weight:600;font-size:46px;line-height:1.3;{move(t0+.5,.6,T,'translateY(50px)')}">{d}</div>
 </div>
 {marca('right:60px;bottom:220px;height:340px;' + move(t0+.2,.7,T,'translateX(500px)'))}
</div>''')
b.append(f'''<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#F8EAE5;{scene(10.2,T,T,.3)}">
 <div style="position:absolute;left:80px;top:240px;color:#1F4E5A;font-family:F,Georgia,serif;font-weight:500;font-size:100px;line-height:1.04;letter-spacing:-2px;{move(10.3,.6,T,'translateY(80px)')}">Quer emagrecer<br><span style="color:#A3553B">com segurança?</span></div>
 <div style="position:absolute;left:80px;top:540px;width:720px;color:#1F4E5A;font-weight:600;font-size:46px;line-height:1.3;{move(10.6,.6,T,'translateY(50px)')}">Consulta particular com endocrinologista e exames em Londrina, com preço justo.</div>
 <div style="position:absolute;left:80px;top:900px;background:#1F4E5A;color:#F8F4F2;font-weight:700;font-size:56px;padding:34px 56px;border-radius:80px;box-shadow:0 14px 36px rgba(22,58,67,.25);z-index:5;{move(10.9,.6,T,'scale(0)','scale(1)')}">Chame no WhatsApp</div>
 <div style="position:absolute;left:80px;top:1070px;color:#1F4E5A;font-weight:600;font-size:40px;{scene(11.2,T,T)}">(43) 98829-7260 · link na bio</div>
 {marca('right:60px;bottom:300px;height:380px;' + move(10.5,.7,T,'translateX(600px)'))}
 {foot(INFO)}
</div>''')
reel('r3', T, '\n'.join(b))
print('ok')
