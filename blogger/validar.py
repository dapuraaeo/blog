from pathlib import Path
import csv,json
base=Path(__file__).resolve().parent
with (base/'taxonomia.csv').open(encoding='utf-8') as f: rows=list(csv.DictReader(f))
with (base.parent/'pilares/subgrupos.csv').open(encoding='utf-8') as f: original=list(csv.DictReader(f))
assert len(rows)==len(original)==41
assert len({r['eixo'] for r in rows})==16
assert len({r['subgrupo_id'] for r in rows})==41
for a,b in zip(rows,original):
    assert (a['eixo'],a['grupo'],a['subgrupo_id'],a['subgrupo'],a['site_subgrupo'])==(b['eixo'],b['grupo'],b['subgrupo_id'],b['subgrupo'],b['url_ancora']), (a,b)
    assert a['blogger_subgrupo'].startswith('https://dapuraaeo.blogspot.com/#eixo-')
p=json.loads((base/'publicacoes.json').read_text(encoding='utf-8'))
assert p['organizacao']=='https://dapura.ia.br/#organizacao'
for item in p['publicacoes']:
    assert item['subgrupo_principal'] in {r['subgrupo_id'] for r in rows}
    assert item['status']=='publicado_verificado' and item['url'].startswith(p['canal'])
    assert 'https://dapura.ia.br/' in item['referencias_no_corpo']
    assert item['anterior'] or item.get('motivo_anterior_ausente')
print('OK: 16 grupos, 41 subgrupos, manifesto de publicações coerente.')
