"""YouTube Shorts da semana 04 a 10/01/2027 (terça e quinta).
s1 (ter 05/01) — Dengue: El Niño pode aumentar os casos no início de 2027 (Ministério da Saúde, 27/12/2026); regional de Londrina lidera no PR (Sesa)
s2 (qui 07/01) — Janeiro Branco 2027: "Saúde mental não é tarefa para uma pessoa só" — 3 jeitos de cuidar
Render: python3 semanas/2027-01-04/shorts.py && node engine/render.js semanas/2027-01-04 s
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from lib import *

T = 15
SER = 'font-family:F,Georgia,serif;font-weight:500'


def short(name, intro, passos, final):
    b = ['<div class="ring" style="width:1100px;height:1100px;right:-450px;top:500px"></div>']
    kick, big, big_size, txt, fonte = intro
    b.append(f'''<div style="position:absolute;left:80px;top:260px;width:920px;{scene(0.1,3.2,T)}">
 <div style="color:#DFA190;font-weight:700;font-size:56px;{move(0.1,.6,T,'translateY(50px)')}">{kick}</div>
 <div style="color:#F8F4F2;{SER};font-size:{big_size}px;line-height:.98;letter-spacing:-4px;margin-top:14px;transform-origin:left top;{move(0.4,.7,T,'scale(.3)','scale(1)')}">{big}</div>
 <div style="color:#F8F4F2;font-weight:600;font-size:54px;line-height:1.2;width:760px;margin-top:28px;{move(1.0,.6,T,'translateY(40px)')}">{txt}</div>
 <div style="color:#F1D6CF;font-weight:400;font-size:32px;margin-top:30px;{move(1.4,.5,T,'translateY(30px)')}">{fonte}</div></div>
{marca('right:-80px;bottom:260px;height:420px;' + scene(0.5,3.2,T))}''')
    for i, (n, t, d, bg) in enumerate(passos):
        t0 = 3.2 + i * 2.8; t1 = t0 + 2.8
        bgc = {'l': '#F8EAE5', 'y': '#F1D6CF', 'g': '#1F4E5A'}[bg]
        fc = '#F8F4F2' if bg == 'g' else '#1F4E5A'
        nc = '#DFA190' if bg == 'g' else '#A3553B'
        b.append(f'''<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:{bgc};{scene(t0,t1,T,.25)}">
 <div style="position:absolute;left:80px;top:220px;color:{nc};{SER};font-size:420px;line-height:.8;transform-origin:left top;{move(t0+.05,.6,T,'scale(.2)','scale(1)')}">{n}</div>
 <div style="position:absolute;left:80px;top:640px;width:900px;color:{fc}">
  <div style="{SER};font-size:{84 if len(t) >= 16 else 100}px;line-height:1.04;letter-spacing:-2px;{move(t0+.3,.6,T,'translateY(70px)')}">{t}</div>
  <div style="width:660px;margin-top:36px;font-weight:600;font-size:46px;line-height:1.3;{move(t0+.5,.6,T,'translateY(50px)')}">{d}</div>
 </div>
 {marca('right:60px;bottom:220px;height:340px;' + move(t0+.2,.7,T,'translateX(500px)'))}
</div>''')
    h1, h2, sub = final
    b.append(f'''<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#F8EAE5;{scene(11.6,T,T,.3)}">
 <div style="position:absolute;left:80px;top:240px;color:#1F4E5A;{SER};font-size:100px;line-height:1.04;letter-spacing:-2px;{move(11.7,.6,T,'translateY(80px)')}">{h1}<br><span style="color:#A3553B">{h2}</span></div>
 <div style="position:absolute;left:80px;top:560px;width:720px;color:#1F4E5A;font-weight:600;font-size:46px;line-height:1.3;{move(12.0,.6,T,'translateY(50px)')}">{sub}</div>
 <div style="position:absolute;left:80px;top:860px;background:#1F4E5A;color:#F8F4F2;font-weight:700;font-size:56px;padding:34px 56px;border-radius:80px;box-shadow:0 14px 36px rgba(22,58,67,.25);z-index:5;{move(12.3,.6,T,'scale(0)','scale(1)')}">Agende no WhatsApp</div>
 <div style="position:absolute;left:80px;top:1030px;color:#1F4E5A;font-weight:600;font-size:40px;{scene(12.6,T,T)}">(43) 98829-7260</div>
 {marca('right:60px;bottom:300px;height:380px;' + move(11.9,.7,T,'translateX(600px)'))}
 {foot(INFO)}
</div>''')
    reel(name, T, '\n'.join(b))




# ============ S1 — TER 05/01 — Dengue e El Niño ============
short('s1',
      ('Dengue em 2027:', 'El Niño', 220, 'pode aumentar os casos no começo do ano, alerta o Ministério da Saúde.', 'E a regional de Londrina lidera os casos no Paraná (Sesa).'),
      [('1', 'Água parada, não', 'Uma olhada por semana em vasos, pneus, garrafas e calhas.', 'l'),
       ('2', 'Caixa tampada', 'Caixa d’água sempre fechada e lixo em saco bem amarrado.', 'y'),
       ('3', 'Febre? Avalie', 'Febre com dor no corpo, atrás dos olhos ou manchas: procure atendimento.', 'g')],
      ('Febre e dor no corpo?', 'Não espere.', 'Clínico geral e exames em Londrina, com preço justo, pelo WhatsApp.'))

# ============ S2 — QUI 07/01 — Janeiro Branco 2027 ============
short('s2',
      ('Janeiro Branco 2027:', 'Juntos.', 240, 'Saúde mental não é tarefa para uma pessoa só. É o tema da campanha.', 'Instituto Janeiro Branco'),
      [('1', 'Converse', 'Fale do que sente com alguém de confiança. E escute também.', 'l'),
       ('2', 'Cuide da rotina', 'Sono, alimentação e movimento também cuidam da mente.', 'y'),
       ('3', 'Peça ajuda', 'Sinais que duram semanas? Procure um profissional. Em crise, ligue&nbsp;188.', 'g')],
      ('Cuidar da mente', 'é cuidar da saúde.', 'Consulta particular com especialistas em Londrina, com preço justo.'))
