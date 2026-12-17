"""Gera posts.json (calendário + legendas) da semana 21 a 27/12/2026."""
import json, os, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))

WA = '📲 WhatsApp oficial: (43) 98829-7260, ou toque no link da bio'
D = '*em relação ao preço particular de tabela.'
INFO = 'Conteúdo informativo, não substitui consulta médica.'

def files(prefix):
    return sorted(os.path.basename(f) for f in glob.glob(f'out/{prefix}*') if f.endswith(('.png', '.mp4')) and '_fb' not in f)

posts = [
 dict(id='p1', data='2026-12-21', turno='manha', tipo='carrossel', tema='Ceia de Natal — 5 cuidados com a comida (intoxicação alimentar)', arquivos=files('p1_'),
      legenda=f"""Ceia de Natal no calor de Londrina? 5 cuidados para a comida não estragar a festa 🎄👇

⏱️ No máximo 2 horas fora da geladeira: salpicão, maionese, carnes e doces com creme. Em dia muito quente, só 1 hora
❄️ Descongele na geladeira, nunca sobre a pia ou a bancada
🍗 Não lave o frango: os respingos espalham bactérias. O que protege é cozinhar bem, até o centro
🥡 Sobras em potes rasos, direto para a geladeira. Ficou tempo demais fora? Reaquecer não resolve: descarte
🚨 Procure um médico se tiver sangue nas fezes, febre alta, dor forte na barriga ou vômitos que não param

Crianças pequenas, idosos e gestantes precisam de atenção redobrada. Passou mal e não melhora? Evite remédio por conta própria. Consulta particular com clínico geral e especialistas em Londrina, com preço justo, em poucos minutos pelo celular.
{WA}

Mande para quem vai preparar a ceia este ano 🧡
{INFO}"""),
 dict(id='p2', data='2026-12-23', turno='manha', tipo='carrossel', tema='Mito ou verdade — festas, álcool e exames de sangue', arquivos=files('p2_'),
      legenda=f"""Vai fazer exames de sangue no começo do ano? 4 dúvidas depois das festas 🥂👇

❌ MITO: um brinde não muda nada. O álcool pode alterar triglicerídeos, colesterol e glicose. Muitos laboratórios pedem até 72 horas sem beber antes do exame
✅ VERDADE: a rotina conta. Para o exame mostrar o seu dia a dia, mantenha a alimentação de sempre nos dias antes
❌ MITO: todo exame pede 12 horas de jejum. O preparo muda de exame para exame: siga a orientação do laboratório
✅ VERDADE: dá para se organizar já. Mande a foto do pedido médico agora e faça os exames com calma depois das festas

Exames nos melhores laboratórios particulares de Londrina, com até 50% de desconto*. Orçamento grátis pelo WhatsApp. Ainda não tem o pedido? Agende uma consulta particular com preço justo.
{WA}

Salve para lembrar em janeiro 📌
{INFO}
{D}"""),
 dict(id='r3', data='2026-12-25', turno='noite', tipo='reels', tema='Anvisa proíbe toxina botulínica falsificada e preenchedor sem registro — 3 cuidados + dermatologista', arquivos=files('r3'),
      legenda=f"""Alerta da Anvisa ⚠️ Em 14/12, a Anvisa mandou apreender lotes falsificados de uma toxina botulínica e um ácido hialurônico injetável sem registro. Antes de qualquer procedimento estético, 3 cuidados 👇

1️⃣ Avaliação antes: converse com um médico, como o dermatologista, antes de aplicar
2️⃣ Produto registrado: peça para ver a embalagem e confira o registro na Anvisa
3️⃣ Preço bom demais? Promoção muito abaixo do normal é sinal de alerta

Sua pele merece segurança 💆‍♀️ Consulta particular com dermatologista em Londrina, com preço justo, em poucos minutos pelo celular.
{WA}

Mande para aquela amiga que vai fazer procedimento nas férias 💬
{INFO}"""),
]
# Instagram: máximo 5 hashtags por post. Ranking em HASHTAGS.md.
TAGS = {
 'p1': '#londrina #londrinaofficial #saudeemprimeirolugar #consultamedica #saudeebemestar',
 'p2': '#londrina #londrinapr #exames #exameslaboratoriais #laboratorioclinico',
 'r3': '#londrina #londrinando #dermatologia #consultamedica #saudedamulher',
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
    semana='2026-12-21',
    status='pendente',          # pendente | aprovado — só publica se 'aprovado'
    instagram_account_id='17841410873155652',
    facebook_page_id='2018258928221781',
    base_url='https://raw.githubusercontent.com/evandroverasted-code/doutoragenda-posts/main/semanas/2026-12-21/out/',
    turnos={'manha': '11:52', 'noite': '18:52'},
    posts=posts)
json.dump(cal, open('posts.json', 'w'), ensure_ascii=False, indent=1)
for p in posts:
    print(p['id'], p['data'], p['turno'], p['tipo'], len(p['arquivos']), 'arquivos', len(p['legenda']), 'chars')
