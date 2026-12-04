"""Gera posts.json (calendário + legendas) da semana 07 a 13/12/2026."""
import json, os, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))

WA = '📲 WhatsApp oficial: (43) 98829-7260, ou toque no link da bio'
D = '*em relação ao preço particular de tabela.'
INFO = 'Conteúdo informativo, não substitui consulta médica.'

def files(prefix):
    return sorted(os.path.basename(f) for f in glob.glob(f'out/{prefix}*') if f.endswith(('.png', '.mp4')) and '_fb' not in f)

posts = [
 dict(id='p1', data='2026-12-07', turno='manha', tipo='carrossel', tema='Dezembro Laranja — 4 sinais do câncer de pele', arquivos=files('p1_'),
      legenda=f"""O câncer de pele é o mais comum no Brasil, segundo o Inca 🧡 Dezembro Laranja é o mês de olhar para a pele. 4 sinais que merecem a avaliação de um dermatologista 👇

🔎 Pinta que muda de tamanho, formato ou cor
🩹 Ferida que não cicatriza depois de semanas
🍂 Mancha áspera, que descama e volta
🩸 Pinta ou caroço que sangra sem motivo

Nenhum sinal confirma nada sozinho: quem avalia é o dermatologista.

Verão chegando ☀️ Protetor todo dia, chapéu e sombra nas horas de sol forte. E consulta particular com dermatologista em Londrina, com preço justo.
{WA}

Mande para quem vive no sol sem protetor 🧡
{INFO}"""),
 dict(id='p2', data='2026-12-09', turno='manha', tipo='carrossel', tema='Mito ou verdade — "rosto de ferritina" e exames de ferro', arquivos=files('p2_'),
      legenda=f""""Rosto de ferritina": dá para ver falta de ferro no espelho? 🪞 A trend viralizou, mas os médicos alertam. 4 dúvidas 👇

❌ MITO: olheira confirma falta de ferro. Olheiras, palidez e queda de cabelo têm muitas causas, como sono, estresse e até a luz da foto
✅ VERDADE: a ferritina mede o estoque de ferro e pode baixar antes da hemoglobina
✅ VERDADE: dá para ter falta de ferro sem anemia. Quem avalia os exames é o médico
❌ MITO: tomar ferro por conta própria não faz mal. Sem orientação, pode atrasar o diagnóstico e causar efeitos indesejados

Hemograma e ferritina em Londrina, nos melhores laboratórios particulares, com até 50% de desconto*. Mande a foto do pedido médico e receba o orçamento grátis.
{WA}

Salve e mande para quem já se identificou com a trend 📌
{INFO}
{D}"""),
 dict(id='r3', data='2026-12-11', turno='noite', tipo='reels', tema='Covid em alta antes das festas — consulta com clínico geral e exames', arquivos=files('r3'),
      legenda=f"""Antes das festas: a Covid voltou a subir 🎄 Segundo infectologista da SBPC/ML, os casos mais que triplicaram em um mês 👇

1️⃣ Com sintomas? Evite a festa. Se precisar sair, use máscara
2️⃣ Faça o teste: o teste rápido funciona melhor nos primeiros dias. Depois, o médico pode pedir o RT-PCR
3️⃣ Piorou? Idosos e quem tem diabetes ou pressão alta: procure o médico

Gripou e não melhora? Consulta particular com clínico geral e exames em Londrina, com preço justo.
{WA}

Mande para o grupo da família antes da ceia 💚
{INFO}"""),
]
# Instagram: máximo 5 hashtags por post. Ranking em HASHTAGS.md.
TAGS = {
 'p1': '#londrina #londrinapr #dermatologia #consultamedica #saudeemprimeirolugar',
 'p2': '#londrina #londrinando #exames #exameslaboratoriais #laboratorioclinico',
 'r3': '#londrina #londrinaofficial #clinicamedica #consultamedica #saudepublica',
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
    semana='2026-12-07',
    status='pendente',          # pendente | aprovado — só publica se 'aprovado'
    instagram_account_id='17841410873155652',
    facebook_page_id='2018258928221781',
    base_url='https://raw.githubusercontent.com/evandroverasted-code/doutoragenda-posts/main/semanas/2026-12-07/out/',
    turnos={'manha': '11:52', 'noite': '18:52'},
    posts=posts)
json.dump(cal, open('posts.json', 'w'), ensure_ascii=False, indent=1)
for p in posts:
    print(p['id'], p['data'], p['turno'], p['tipo'], len(p['arquivos']), 'arquivos', len(p['legenda']), 'chars')
