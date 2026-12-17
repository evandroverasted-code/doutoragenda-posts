"""YouTube Shorts da semana 21 a 27/12/2026 (terça e quinta).
s1 (ter 22/12) — Vai viajar? Sesa-PR alerta para sarampo e febre amarela nas férias (15/12/2026)
s2 (qui 24/12) — Leptospirose: 307 casos e 21 mortes no Paraná em 2026; El Niño e chuvas (Sesa-PR, 15/12/2026)
Render: python3 semanas/2026-12-21/shorts.py && node engine/render.js semanas/2026-12-21 s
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


# ============ S1 — TER 22/12 — Sarampo e febre amarela nas férias ============
short('s1',
      ('Vai viajar nas férias?', '15 dias', 230, 'é o tempo para a vacina do sarampo começar a proteger.', 'Sesa-PR, 15/12/2026'),
      [('1', 'Sarampo nas Américas', 'A Opas classifica o risco como muito alto. Atenção a Bolívia, Argentina e Paraguai.', 'l'),
       ('2', 'Febre amarela', 'Vai para área com recomendação? Vacine pelo menos 10 dias antes.', 'y'),
       ('3', 'Caderneta em dia', 'Na dúvida, leve a caderneta a uma unidade de saúde e confira.', 'g')],
      ('Febre ou manchas', 'na volta?', 'Consulta particular com clínico geral em Londrina, com preço justo.'))

# ============ S2 — QUI 24/12 — Leptospirose no Paraná ============
short('s2',
      ('Chuva forte no Paraná', '307', 300, 'casos de leptospirose no estado em 2026, com 21 mortes.', 'Sesa-PR, 15/12/2026'),
      [('1', 'Água de enchente', 'Evite contato com enxurrada, lama e água de alagamento.', 'l'),
       ('2', 'De 7 a 14 dias', 'É quando os sintomas costumam aparecer depois do contato.', 'y'),
       ('3', 'Febre de repente', 'Com dor de cabeça e dor na batata da perna? Procure um médico e conte do contato com a água.', 'g')],
      ('Febre depois', 'da chuva?', 'Consulta particular com clínico geral e exames em Londrina, com preço justo.'))
