# Biblioteca editorial complementar — daPura AEO

## R267 — biblioteca publicada
[Temas pesquisáveis](https://dapuraaeo.blogspot.com/#topicos), [Mapa estratégico](https://dapuraaeo.blogspot.com/#mapa-estrategico), [18 FAQs editoriais](https://dapuraaeo.blogspot.com/#faq) e [abrangência oficial](https://dapura.ia.br/abrangencia/). Os 16 grupos, 41 subgrupos, 41 destinos institucionais, artigo inaugural e sitemap próprios foram preservados. Novo conteúdo editorial deve continuar original; não reproduzir a matriz do mapa nem as 124 FAQs institucionais.

**Canal:** [https://dapuraaeo.blogspot.com/](https://dapuraaeo.blogspot.com/). **Fonte institucional:** [https://dapura.ia.br/](https://dapura.ia.br/). A biblioteca não é uma cópia do site institucional: publica artigos originais, guias e aplicações, enquanto o site conserva páginas-pilar, serviços, planos, FAQ e contato. Cada publicação tem canonical próprio e a mesma entidade publicadora.

## Taxonomia e rastreabilidade
- [Mapa de 16 grupos e 41 subgrupos](taxonomia.csv), com identificadores estáveis E01–E16 e E01-S01 etc., na mesma ordem do [inventário institucional](../pilares/subgrupos.csv). Cada URL local referencia seu subgrupo correspondente; não é relação de equivalência ontológica.
- [Manifesto de publicações observadas](publicacoes.json); somente URLs efetivamente publicadas entram nele. Primeiro artigo: [Por que minha empresa não aparece nas respostas das IAs? Um diagnóstico em cinco etapas](https://dapuraaeo.blogspot.com/2026/12/blog-post.html). O manual de 1.000 temas/lemas é planejamento, não inventário de artigos publicados.
- [Schema dos dois documentos](https://github.com/dapuraaeo/schema/tree/main/blogger) · [grafo editorial tipado](https://github.com/dapuraaeo/knowledge-graph/tree/main/canais/blogger).

## Regra editorial
1. Selecione a pergunta real e o subgrupo canônico; confira intenção, dor, entidades e fontes na taxonomia institucional.
2. Aplique o tema/lema e três perspectivas dos grafos pertinentes quando o planejamento as definir; não repita palavras-chave ou URLs arbitrariamente.
3. Produza resposta direta, desenvolvimento próprio, exemplos verificáveis e limites. A mesma pergunta pode receber um aprofundamento distinto no Blogger; não republique o mesmo artigo.
4. Referencie o site oficial, página-pilar/subgrupo pertinente, fonte primária e artigo anterior quando existir e tiver relação editorial útil. O inaugural não tem anterior.
5. Registre canonical, data, autoria, identificador editorial, categoria e referências reais; não invente QIDs. Teste publicação antes de atualizar o manifesto.
6. Mantenha conteúdos públicos acessíveis, imagens demonstrativas identificadas, links úteis e descrição única. Não publique credenciais, dados de clientes ou documentos de operação.

**Indicadores:** [guia visual](https://dapuraaeo.blogspot.com/#indicadores), com três imagens ilustrativas oficiais, [Painel à Vista](https://dapura.ia.br/#painel-a-vista), [auditoria](https://dapura.ia.br/aeo/auditoria/) e [planos](https://dapura.ia.br/aeo/precos/). O acesso individual e métricas reais pertencem à Área do Cliente, não à biblioteca pública.

## Verificação
Execute `python blogger/validar.py` a partir da raiz. O validador compara 41 vínculos com a taxonomia oficial já existente e verifica o registro editorial. Sitemaps e dados estruturados facilitam descoberta e interpretação, mas não garantem indexação, classificação, citação nem recomendação.
