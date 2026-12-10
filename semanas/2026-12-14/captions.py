"""Gera posts.json (calendário + legendas) da semana 14 a 20/12/2026."""
import json, os, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))

WA = '📲 WhatsApp oficial: (43) 98829-7260, ou toque no link da bio'
D = '*em relação ao preço particular de tabela.'
INFO = 'Conteúdo informativo, não substitui consulta médica.'

def files(prefix):
    return sorted(os.path.basename(f) for f in glob.glob(f'out/{prefix}*') if f.endswith(('.png', '.mp4')) and '_fb' not in f)

posts = [
 dict(id='p1', data='2026-12-14', turno='manha', tipo='carrossel', tema='Verão em Londrina — 5 sinais de alerta no calor', arquivos=files('p1_'),
      legenda=f"""O calor forte está chegando ☀️ O Simepar prevê a segunda quinzena de dezembro mais quente e com mais sol no Paraná. Os sinais de que o corpo não está dando conta, segundo o Ministério da Saúde 👇

😵 Tontura e fraqueza
🤕 Dor de cabeça e náusea
💦 Suor demais e cãibras
🚨 Confusão ou desmaio: é emergência, ligue 192 (Samu)

Mais cuidado com idosos, crianças, gestantes e quem tem diabetes, problemas no coração ou nos rins.

Água ao longo do dia, roupa leve e sol forte só fora do horário de pico. Tem pressão alta, diabetes ou toma remédio contínuo? Converse com o seu médico sobre o verão. Consulta particular com clínico geral e especialistas em Londrina, com preço justo, em poucos minutos pelo celular.
{WA}

Mande para quem vai passar o fim de ano no sol 🧡
{INFO}"""),
 dict(id='p2', data='2026-12-16', turno='manha', tipo='carrossel', tema='Mito ou verdade — check-up de fim de ano', arquivos=files('p2_'),
      legenda=f"""Check-up de fim de ano: 4 dúvidas antes de fechar 2026 🩺👇

❌ MITO: todo mundo faz os mesmos exames. Quem define é o médico, pela sua idade, histórico e hábitos
✅ VERDADE: alguns exames aparecem muito. Hemograma, glicemia, colesterol, triglicerídeos e tireoide costumam entrar no check-up
❌ MITO: se estou bem, não preciso. Colesterol alto e glicose alterada muitas vezes não dão sintomas no começo
✅ VERDADE: dá para comparar antes. Com o pedido médico em mãos, você vê o valor dos exames antes de decidir

Exames nos melhores laboratórios particulares de Londrina, com até 50% de desconto*. Mande a foto do pedido médico e receba o orçamento grátis. Ainda não tem o pedido? Agende uma consulta particular com preço justo.
{WA}

Salve para não esquecer antes das férias 📌
{INFO}
{D}"""),
 dict(id='r3', data='2026-12-18', turno='noite', tipo='reels', tema='Anvisa aprova a 1ª caneta emagrecedora feita no Brasil — 3 cuidados + endocrinologista', arquivos=files('r3'),
      legenda=f"""A Anvisa aprovou, em 07/12, a primeira caneta para emagrecer fabricada no Brasil 💉 Antes de pensar nela, 3 cuidados 👇

1️⃣ Não é para todo mundo: quem indica é o médico, depois de avaliar você
2️⃣ Só com receita: desde 2025, a farmácia retém a receita dessas canetas
3️⃣ Com acompanhamento: consultas, exames, alimentação e atividade física

Nada de usar por conta própria ou por indicação de amiga 🙅‍♀️

Quer emagrecer com segurança? Consulta particular com endocrinologista e exames em Londrina, com preço justo.
{WA}

Mande para aquela amiga que já perguntou da caneta 💬
{INFO}"""),
]
# Instagram: máximo 5 hashtags por post. Ranking em HASHTAGS.md.
TAGS = {
 'p1': '#londrina #londrinapr #clinicamedica #saudeemprimeirolugar #saudeebemestar',
 'p2': '#londrina #londrinando #checkup #exameslaboratoriais #examesderotina',
 'r3': '#londrina #londrinaofficial #endocrinologia #emagrecimentocomsaude #consultamedica',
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
    semana='2026-12-14',
    status='pendente',          # pendente | aprovado — só publica se 'aprovado'
    instagram_account_id='17841410873155652',
    facebook_page_id='2018258928221781',
    base_url='https://raw.githubusercontent.com/evandroverasted-code/doutoragenda-posts/main/semanas/2026-12-14/out/',
    turnos={'manha': '11:52', 'noite': '18:52'},
    posts=posts)
json.dump(cal, open('posts.json', 'w'), ensure_ascii=False, indent=1)
for p in posts:
    print(p['id'], p['data'], p['turno'], p['tipo'], len(p['arquivos']), 'arquivos', len(p['legenda']), 'chars')
