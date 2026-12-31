"""Gera posts.json (calendário + legendas) da semana 04 a 10/01/2027."""
import json, os, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))

WA = '📲 WhatsApp oficial: (43) 98829-7260, ou toque no link da bio'
D = '*em relação ao preço particular de tabela.'
INFO = 'Conteúdo informativo, não substitui consulta médica.'

def files(prefix):
    return sorted(os.path.basename(f) for f in glob.glob(f'out/{prefix}*') if f.endswith(('.png', '.mp4')) and '_fb' not in f)

posts = [
 dict(id='p1', data='2027-01-04', turno='manha', tipo='carrossel', tema='Diarreia no verão — 5 cuidados (Sesa: 85 surtos no PR em 2026, norovírus lidera)', arquivos=files('p1_'),
      legenda=f"""Calor, comida fora da geladeira e água de procedência duvidosa: o verão é a época da diarreia ☀️ O Paraná teve 85 surtos de doenças diarreicas em 2026, e mais da metade dos casos veio nos meses mais quentes, segundo a Secretaria da Saúde (Sesa). O norovírus é o vírus mais encontrado. 5 cuidados que evitam 👇

🧼 Mãos lavadas: antes de comer e de cozinhar, depois do banheiro e da troca de fraldas
🧊 Comida na geladeira: fria abaixo de 5 °C, quente acima de 60 °C. Nada de prato parado no calor
🍽️ Cozinha limpa: higienize bancadas, tábuas e utensílios e proteja a comida de insetos
💧 Água de confiança: tratada, em vasilha limpa e tampada. Em viagem, atenção à água do destino
🏊 Banho só em água própria: rio, lago ou piscina sem cuidado podem transmitir vírus

Não melhorou? Febre, sangue nas fezes, boca seca, pouco xixi ou diarreia que não passa pedem avaliação médica. Crianças e idosos, atenção redobrada. Consulta particular com clínico geral em Londrina, com preço justo, em poucos minutos pelo celular.
{WA}

Salve e mande para quem vai viajar nas férias 🧳
{INFO}"""),
 dict(id='p2', data='2027-01-06', turno='manha', tipo='carrossel', tema='Mito ou verdade — vitamina D (sol, excesso, suplemento, grupos de risco — SBEM/SBPC)', arquivos=files('p2_'),
      legenda=f"""Vitamina D: 4 dúvidas de verão ☀️👇 Respostas com base no posicionamento das sociedades brasileiras de endocrinologia (SBEM) e de patologia clínica (SBPC/ML).

✅ VERDADE: o sol é a principal fonte. Para a maioria das pessoas, a vitamina D vem da pele exposta ao sol; a alimentação contribui menos. E não esqueça o protetor solar nos horários de sol forte
❌ MITO: quanto mais alta, melhor. Acima de 60 ng/mL não há benefício comprovado, e o excesso pode fazer mal
❌ MITO: todo mundo precisa de suplemento. Sem deficiência, não há benefício evidente. Quem indica suplemento é o médico
✅ VERDADE: alguns grupos pedem mais atenção. Idosos, gestantes, quem fez cirurgia bariátrica ou tem osteoporose: converse com o médico sobre o exame

O médico pediu o exame de vitamina D ou outros exames? Faça nos melhores laboratórios particulares de Londrina, com até 50% de desconto*. Orçamento grátis pelo WhatsApp: é só mandar a foto do pedido. Precisa de consulta? Especialistas com preço justo.
{WA}

{INFO}
{D}"""),
 dict(id='r3', data='2027-01-08', turno='noite', tipo='reels', tema='Suplemento do TikTok? 3 checagens antes de tomar (Anvisa: ashwagandha proibida; recolhimento de suplementos)', arquivos=files('r3'),
      legenda=f"""Viu um suplemento “milagroso” no TikTok? 👀 Cuidado: o da moda pode ser proibido. 3 checagens antes de tomar qualquer um 👇

1️⃣ É permitido? A ashwagandha, famosa nas redes, é proibida no Brasil: não tem registro e não está na lista de ingredientes autorizados, segundo a Anvisa
2️⃣ Confira o rótulo: fabricante, CNPJ e registro. Em dezembro, a Anvisa mandou recolher suplementos de uma fábrica por falhas graves na produção
3️⃣ Fale com o médico: nem todo mundo precisa de suplemento, e quem avalia é um profissional de saúde

Na dúvida, pergunte ao médico antes de comprar. Consulta particular com especialistas em Londrina, com preço justo, em poucos minutos pelo celular.
{WA}

Mande para aquela amiga que compra tudo o que vê nas redes 😉
{INFO}"""),
]
# Instagram: máximo 5 hashtags por post. Ranking em HASHTAGS.md.
TAGS = {
 'p1': '#londrina #londrinapr #saudepublica #clinicamedica #saudeebemestar',
 'p2': '#londrina #londrinando #exames #exameslaboratoriais #endocrinologia',
 'r3': '#londrina #londrinaofficial #consultamedica #saudeemprimeirolugar #medicina',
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
    semana='2027-01-04',
    status='pendente',          # pendente | aprovado — só publica se 'aprovado'
    instagram_account_id='17841410873155652',
    facebook_page_id='2018258928221781',
    base_url='https://raw.githubusercontent.com/evandroverasted-code/doutoragenda-posts/main/semanas/2027-01-04/out/',
    turnos={'manha': '11:52', 'noite': '18:52'},
    posts=posts)
json.dump(cal, open('posts.json', 'w'), ensure_ascii=False, indent=1)
for p in posts:
    print(p['id'], p['data'], p['turno'], p['tipo'], len(p['arquivos']), 'arquivos', len(p['legenda']), 'chars')
