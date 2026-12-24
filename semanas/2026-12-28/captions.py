"""Gera posts.json (calendário + legendas) da semana 28/12/2026 a 03/01/2027."""
import json, os, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))

WA = '📲 WhatsApp oficial: (43) 98829-7260, ou toque no link da bio'
D = '*em relação ao preço particular de tabela.'
INFO = 'Conteúdo informativo, não substitui consulta médica.'

def files(prefix):
    return sorted(os.path.basename(f) for f in glob.glob(f'out/{prefix}*') if f.endswith(('.png', '.mp4')) and '_fb' not in f)

posts = [
 dict(id='p1', data='2026-12-28', turno='manha', tipo='carrossel', tema='Janeiro Branco — 5 sinais de que a mente pede cuidado (OMS: 1 bilhão)', arquivos=files('p1_'),
      legenda=f"""Janeiro Branco começa nesta semana 🤍 Cuidar da mente também é cuidar da saúde. Mais de 1 bilhão de pessoas vivem com alguma condição de saúde mental no mundo, segundo a OMS. 5 sinais de que a mente pede cuidado 👇

😴 Sono bagunçado: dificuldade para dormir ou vontade de dormir o tempo todo
🫥 Sem vontade de nada: perdeu o prazer no que antes gostava de fazer
🧠 Cabeça que não foca: falta de concentração e de memória no dia a dia
😤 Irritação fora do normal: pouca paciência com tudo e com todos, sem um motivo claro
🚪 Vontade de se isolar: fugir dos encontros com a família e os amigos

Os sinais duram semanas e atrapalham a rotina? Pedir ajuda é cuidado, não fraqueza. Converse com um profissional. Consulta particular com especialistas em Londrina, com preço justo, em poucos minutos pelo celular.
{WA}

Em crise, ligue 188 (CVV), 24 horas, ou procure o pronto atendimento.

Mande para alguém que você quer bem 🤍
{INFO}"""),
 dict(id='p2', data='2026-12-30', turno='manha', tipo='carrossel', tema='Mito ou verdade — exames de dengue (NS1, sorologia, reinfecção)', arquivos=files('p2_'),
      legenda=f"""Dengue e exames: 4 dúvidas 🦟👇 A regional de Londrina lidera os casos confirmados no Paraná em 2026, segundo a Sesa. E o verão, com calor e chuva, está só começando.

✅ VERDADE: o NS1 é para os primeiros dias. Segundo a Anvisa, o teste NS1 é indicado até o 5º dia de sintomas
❌ MITO: a sorologia já mostra no 1º dia. Em geral, a sorologia (IgM/IgG) é feita a partir do 6º dia de sintomas
❌ MITO: quem já teve não pega de novo. São 4 tipos de vírus: dá para ter dengue até 4 vezes na vida (Ministério da Saúde)
✅ VERDADE: febre alta pede avaliação. Procure um médico e evite remédio por conta própria. Dor forte na barriga, vômitos que não param ou sangramento: atendimento na hora

Com o pedido médico, faça seus exames nos melhores laboratórios particulares de Londrina, com até 50% de desconto*. Orçamento grátis pelo WhatsApp: é só mandar a foto do pedido. Precisa de consulta? Clínico geral com preço justo.
{WA}

E não esqueça: 10 minutinhos por semana para olhar vasos, calhas e ralos 💧
{INFO}
{D}"""),
 dict(id='r3', data='2027-01-01', turno='noite', tipo='reels', tema='Ano Novo — meta de saúde de 2027 que sai do papel: consulta, exames e movimento', arquivos=files('r3'),
      legenda=f"""Feliz 2027! 🥂 Que tal uma meta de saúde que sai do papel? 3 passos para começar em janeiro 👇

1️⃣ Consulta de rotina: comece com um clínico geral, que olha a sua saúde como um todo
2️⃣ Exames do pedido: com o pedido médico, exames com até 50% de desconto*
3️⃣ Corpo em movimento: a OMS recomenda de 150 a 300 minutos de atividade física por semana para adultos

Atendimento particular de qualidade, com preço justo e sem burocracia: consulta e exames em Londrina, em poucos minutos pelo celular.
{WA}

Marque quem vai começar 2027 com você 💪
{INFO}
{D}"""),
]
# Instagram: máximo 5 hashtags por post. Ranking em HASHTAGS.md.
TAGS = {
 'p1': '#londrina #londrinaofficial #janeirobranco #saudemental #saudeemprimeirolugar',
 'p2': '#londrina #londrinapr #dengue #exames #exameslaboratoriais',
 'r3': '#londrina #londrinando #checkup #medicinapreventiva #saudeebemestar',
}
for p in posts:
    linhas = [l for l in p['legenda'].rstrip().split('\n') if not l.startswith('#')]
    p['legenda'] = '\n'.join(linhas).rstrip() + '\n\n' + TAGS[p['id']]
    assert p['legenda'].count('#') == 5, p['id']
    assert 'ORG-' not in p['legenda'], p['id']
for p in posts:
    assert p['arquivos'], p['id']
    assert len(p['legenda']) <= 2200, (p['id'], len(p['legenda']))
    p['publicado'] = {'instagram': None, 'facebook': None}

cal = dict(
    semana='2026-12-28',
    status='pendente',          # pendente | aprovado — só publica se 'aprovado'
    instagram_account_id='17841410873155652',
    facebook_page_id='2018258928221781',
    base_url='https://raw.githubusercontent.com/evandroverasted-code/doutoragenda-posts/main/semanas/2026-12-28/out/',
    turnos={'manha': '11:52', 'noite': '18:52'},
    posts=posts)
json.dump(cal, open('posts.json', 'w'), ensure_ascii=False, indent=1)
for p in posts:
    print(p['id'], p['data'], p['turno'], p['tipo'], len(p['arquivos']), 'arquivos', len(p['legenda']), 'chars')
