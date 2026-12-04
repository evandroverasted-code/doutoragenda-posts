"""Carrossel de apresentação da nova marca (para fixar no topo do Instagram). 5 slides 1080x1350."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from lib import *
HERE = 'file://' + os.getcwd()
NEUTRO = 'Atendimento particular · Londrina-PR'
SW = '<div class="swipe" style="color:#DFA190">Arraste para o lado →</div>'
LOGOC = f'<img src="{A}/logo_claro.png" style="position:absolute;left:80px;top:90px;height:64px;z-index:5">'

page('n1', f'''<div class="ring" style="width:1000px;height:1000px;right:-380px;top:420px"></div>
{LOGOC}<div class="pg" style="color:#F1D6CF">1/5</div>
<div class="h" style="top:300px;font-size:104px;width:880px">O Doutor Agenda está <span>de cara nova.</span></div>
<div class="p" style="top:700px;font-size:38px;color:#F1D6CF;width:640px;font-weight:400">O mesmo cuidado de sempre, agora com uma marca à altura dele.</div>
{marca('right:-60px;bottom:150px;height:520px')}{SW}{foot(NEUTRO)}''')

page('n2', f'''<div class="pg" style="color:#1F4E5A">2/5</div>
<div class="h dk" style="top:110px;font-size:66px;width:820px">Atendimento particular de qualidade, <span>com preço justo.</span></div>
<div class="img" style="left:80px;right:80px;top:330px;height:780px;border-radius:40px;overflow:hidden;box-shadow:0 14px 36px rgba(22,58,67,.22)">
<img src="{HERE}/helo.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 18%">
<div style="position:absolute;left:28px;bottom:28px;background:#F8F4F2;color:#1F4E5A;font-size:24px;font-weight:600;padding:10px 22px;border-radius:30px">Helô Sandoval, embaixadora Doutor Agenda</div></div>
{foot(NEUTRO)}''', bg='y')

itens = [('Consultas', 'Bons médicos e especialistas de Londrina, em consulta particular.'),
         ('Exames e check-ups', 'Nos melhores laboratórios, com até 50% de desconto*.'),
         ('Agilidade', 'Tudo em poucos minutos pelo celular, sem burocracia.')]
cards = ''.join(f'<div class="card" style="top:{350+i*260}px;padding:34px 46px"><h3 style="font-size:50px">{t}</h3><p style="font-size:30px;margin-top:10px">{d}</p></div>' for i, (t, d) in enumerate(itens))
page('n3', f'''<div class="ringd" style="width:800px;height:800px;right:-300px;top:-200px"></div>
<div class="pg" style="color:#1F4E5A">3/5</div>
<div class="h dk" style="top:110px;font-size:72px;width:820px">Bons médicos, <span>clínicas e laboratórios.</span></div>
{cards}{foot()}''', bg='l')

passos = [('1', 'Chame no WhatsApp', 'A Dora, nossa assistente, atende 24 horas.'),
          ('2', 'Escolha', 'O especialista, o exame ou o check-up que você precisa.'),
          ('3', 'Agende', 'Em poucos minutos, sem sair de casa.')]
ps = ''.join(f'''<div style="position:absolute;left:80px;top:{400+i*280}px;display:flex;gap:40px;align-items:flex-start;width:900px">
<div style="font-family:F,Georgia,serif;font-size:150px;line-height:.8;color:#DFA190;width:110px">{n}</div>
<div><div style="font-family:F,Georgia,serif;font-size:54px;color:#F8F4F2;line-height:1.1">{t}</div>
<div style="font-size:30px;color:#F1D6CF;margin-top:10px;width:640px;line-height:1.4">{d}</div></div></div>''' for i, (n, t, d) in enumerate(passos))
page('n4', f'''<div class="pg" style="color:#F1D6CF">4/5</div>
<div class="h" style="top:110px;font-size:76px;width:900px">Simples <span>assim.</span></div>
{ps}{foot(NEUTRO)}''')

page('n5', f'''<div class="ring" style="width:1000px;height:1000px;right:-380px;top:420px"></div>
{LOGOC}<div class="pg" style="color:#F1D6CF">5/5</div>
<div class="h" style="top:300px;font-size:92px;width:880px">Cuidar da saúde <span>pode ser simples.</span></div>
<div class="p" style="top:620px;font-size:36px;color:#F1D6CF;width:700px;font-weight:400">Atendimento particular de qualidade, com preço justo, em Londrina.</div>
<div class="cta" style="top:830px">Agende pelo WhatsApp<small>(43) 98829-7260 · link na bio</small></div>
{foot(NEUTRO)}''')
