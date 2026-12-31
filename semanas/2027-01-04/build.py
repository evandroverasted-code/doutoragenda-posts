"""Semana 04 a 10/01/2027 — Diarreia no verão: 5 cuidados (norovírus, Sesa) (seg), mito ou verdade: vitamina D (qua),
Reels: suplemento do TikTok? 3 checagens antes de tomar (ashwagandha proibida pela Anvisa) (sex 08)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from lib import *

SW = '<div class="swipe" style="color:#DFA190">Arraste para o lado →</div>'

# ============ P1 — SEG 04 — Carrossel Diarreia no verão (7) ============
page('p1_1', f'''<div class="ring" style="width:900px;height:900px;right:-330px;top:300px"></div>
<div class="tag tagy">Verão</div><div class="pg" style="color:#F1D6CF">1/7</div>
<div class="h" style="top:190px;font-size:82px;width:840px">Diarreia no verão: <span>5 cuidados que evitam.</span></div>
<div class="p" style="top:700px;font-size:34px;color:#F1D6CF;width:560px;font-weight:400">O Paraná teve 85 surtos de diarreia em 2026. Mais da metade dos casos veio nos meses quentes (Sesa).</div>
{marca('right:-60px;bottom:170px;height:420px')}{SW}{foot(INFO)}''')
itens = [
 ('Cuidado 1', 'Mãos lavadas', 'Antes de comer e de cozinhar, depois do banheiro e da troca de fraldas.'),
 ('Cuidado 2', 'Comida na geladeira', 'Fria abaixo de 5&nbsp;°C, quente acima de 60&nbsp;°C. Nada de prato parado no calor.'),
 ('Cuidado 3', 'Cozinha limpa', 'Higienize bancadas, tábuas e utensílios. Proteja a comida de insetos.'),
 ('Cuidado 4', 'Água de confiança', 'Tratada, em vasilha limpa e tampada. Viagem? Atenção à água do destino.'),
 ('Cuidado 5', 'Banho só em água própria', 'Rio, lago ou piscina sem cuidado podem passar vírus como o norovírus.'),
]
for i, (k, t, d) in enumerate(itens, start=2):
    page(f'p1_{i}', f'''<div class="ringd" style="width:800px;height:800px;right:-300px;top:-200px"></div>
<div class="tag">Verão</div><div class="pg" style="color:#1F4E5A">{i}/7</div>
<div class="card" style="top:240px;padding:56px 56px"><div class="k" style="font-size:28px">{k}</div><h3 style="font-size:{84 if len(t) < 20 else 70}px">{t}</h3><p style="font-size:40px;margin-top:24px">{d}</p></div>
{marca('right:70px;bottom:170px;height:300px')}
<div class="p" style="bottom:200px;top:auto;font-size:32px;color:#1F4E5A;width:620px">Clínico geral com preço justo?<br><b style="color:#A3553B;font-weight:700">Agende pelo WhatsApp</b></div>
{foot(INFO)}''', bg='l')
page('p1_7', f'''<div class="ring" style="width:900px;height:900px;right:-330px;top:300px"></div>
<div class="pg" style="color:#F1D6CF">7/7</div>
<div class="h" style="top:150px;font-size:76px;width:840px">Não melhorou? <span>Procure um médico.</span></div>
<div class="p" style="top:380px;font-size:34px;color:#F8F4F2;width:600px;font-weight:400">Febre, sangue nas fezes, boca seca, pouco xixi ou diarreia que não passa pedem avaliação. Crianças e idosos: atenção redobrada.</div>
{marca('right:-40px;bottom:170px;height:400px')}
<div class="cta" style="bottom:210px">Agende pelo WhatsApp<small>clínico geral em Londrina, sem burocracia</small></div>{foot(INFO)}''')

# ============ P2 — QUA 06 — Carrossel Mito ou verdade: vitamina D (6) ============
page('p2_1', f'''<div class="ring" style="width:900px;height:900px;right:-330px;top:300px"></div>
<div class="tag tagy">Mito ou verdade?</div><div class="pg" style="color:#F1D6CF">1/6</div>
<div class="h" style="top:190px;font-size:84px;width:820px">Vitamina D: <span>4 dúvidas de verão.</span></div>
<div class="p" style="top:560px;font-size:34px;color:#F1D6CF;width:560px;font-weight:400">Respostas com base no posicionamento das sociedades brasileiras de endocrinologia e de patologia clínica (SBEM e SBPC/ML).</div>
{marca('right:-60px;bottom:170px;height:420px')}{SW}{foot(INFO)}''')
mv = [('VERDADE', 'verd', 'O sol é a principal fonte', 'Para a maioria das pessoas, a vitamina D vem da pele exposta ao sol. A alimentação ajuda menos.'),
      ('MITO', 'mito', 'Quanto mais alta, melhor', 'Acima de 60 ng/mL não há benefício comprovado. E o excesso pode fazer mal.'),
      ('MITO', 'mito', 'Todo mundo precisa de suplemento', 'Sem deficiência, não há benefício evidente. Quem indica é o médico.'),
      ('VERDADE', 'verd', 'Alguns grupos pedem mais atenção', 'Idosos, gestantes, quem fez bariátrica ou tem osteoporose: converse com o médico sobre o exame.')]
for i, (lab, cls, t, d) in enumerate(mv, start=2):
    page(f'p2_{i}', f'''<div class="ringd" style="width:800px;height:800px;right:-300px;top:-200px"></div>
<div class="tag tagy">Mito ou verdade?</div><div class="pg" style="color:#1F4E5A">{i}/6</div>
<div class="card" style="top:240px;padding:56px 56px"><div class="mv {cls}">{lab}</div><h3 style="font-size:{80 if len(t) < 24 else 66}px">{t}</h3><p style="font-size:{40 if len(d) < 100 else 36}px;margin-top:24px">{d}</p></div>
{marca('right:70px;bottom:170px;height:300px')}
<div class="p" style="bottom:200px;top:auto;font-size:32px;color:#1F4E5A;width:620px">Exames com até 50% de desconto*<br><b style="color:#A3553B;font-weight:700">Orçamento grátis no WhatsApp</b></div>
{foot()}''', bg='l')
page('p2_6', f'''<div class="pg" style="color:#1F4E5A">6/6</div>
<div class="h dk" style="top:110px;font-size:70px;width:900px">O médico pediu o exame? <span>Faça sem demora.</span></div>
{helo('left:80px;top:300px;width:520px;height:650px')}
<div class="p" style="left:640px;top:330px;width:370px;font-size:32px;color:#1F4E5A;font-weight:400">Vitamina D e outros exames nos melhores laboratórios de Londrina, com <b style="color:#A3553B;font-weight:700">até 50% de desconto*</b>. Mande a foto do pedido.</div>
<div class="cta ctag" style="left:80px;top:990px">Peça seu orçamento<small>grátis pelo WhatsApp</small></div>{foot()}''', bg='y')

# ============ R3 — SEX 08 noite — Reels: suplemento do TikTok? (13s) ============
T = 13
b = ['<div class="ring" style="width:1100px;height:1100px;right:-450px;top:500px"></div>']
b.append(f'''<div style="position:absolute;left:80px;top:280px;width:920px;{scene(0.1,3.0,T)}">
 <div style="color:#DFA190;font-weight:700;font-size:56px;{move(0.1,.6,T,'translateY(50px)')}">Viu no TikTok?</div>
 <div style="color:#F8F4F2;font-family:F,Georgia,serif;font-weight:500;font-size:100px;line-height:1.02;letter-spacing:-2px;margin-top:14px;width:900px;{move(0.4,.7,T,'translateY(80px)')}">O suplemento da moda pode ser proibido.</div>
 <div style="color:#F1D6CF;font-weight:600;font-size:48px;line-height:1.2;width:700px;margin-top:34px;{move(1.0,.6,T,'translateY(40px)')}">3 checagens antes de tomar qualquer um.</div></div>
{marca('right:-80px;bottom:260px;height:420px;' + scene(0.5,3.0,T))}''')
passos = [('1', 'É permitido?', 'A ashwagandha, famosa nas redes, é proibida no Brasil, segundo a Anvisa.', 'l'),
          ('2', 'Confira o rótulo', 'Fabricante, CNPJ e registro. A Anvisa manda recolher produtos irregulares.', 'y'),
          ('3', 'Fale com o médico', 'Nem todo mundo precisa de suplemento. Quem avalia é um profissional.', 'g')]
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
 <div style="position:absolute;left:80px;top:240px;color:#1F4E5A;font-family:F,Georgia,serif;font-weight:500;font-size:100px;line-height:1.04;letter-spacing:-2px;{move(10.3,.6,T,'translateY(80px)')}">Na dúvida,<br><span style="color:#A3553B">pergunte ao médico.</span></div>
 <div style="position:absolute;left:80px;top:540px;width:760px;color:#1F4E5A;font-weight:600;font-size:46px;line-height:1.3;{move(10.6,.6,T,'translateY(50px)')}">Consulta particular com especialistas em Londrina, com preço justo.</div>
 <div style="position:absolute;left:80px;top:900px;background:#1F4E5A;color:#F8F4F2;font-weight:700;font-size:56px;padding:34px 56px;border-radius:80px;box-shadow:0 14px 36px rgba(22,58,67,.25);z-index:5;{move(10.9,.6,T,'scale(0)','scale(1)')}">Chame no WhatsApp</div>
 <div style="position:absolute;left:80px;top:1070px;color:#1F4E5A;font-weight:600;font-size:40px;{scene(11.2,T,T)}">(43) 98829-7260 · link na bio</div>
 {marca('right:60px;bottom:300px;height:380px;' + move(10.5,.7,T,'translateX(600px)'))}
 {foot(INFO)}
</div>''')
reel('r3', T, '\n'.join(b))
print('ok')
