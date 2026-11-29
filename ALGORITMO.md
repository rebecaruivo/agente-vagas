# Algoritmo de inscrição em vagas

Entrada: nada (rodada de busca automática) ou uma vaga específica (URL ou texto).
Saída: lista ranqueada de vagas, currículos adaptados, respostas do formulário e registro em `candidaturas/`.

Fluxo de uma rodada: **Passo 0 (buscar e filtrar)** → para cada vaga aprovada, Passos 1–10 → relatório final da rodada.

Regras invioláveis (os valores pessoais vêm de `perfil/perfil.md` e `perfil/config.json`)
1. **Verdade**: só afirme o que está em `perfil/perfil.md`. Reescrever, reordenar e enfatizar pode; inventar, não.
2. **Nunca cite a vaga nem a empresa** no currículo nem em campos do formulário, a não ser que o campo peça explicitamente (ex.: "Por que você quer trabalhar na X?").
3. **Datas por tipo de vaga**: use as regras da seção "Regras de datas" do perfil (ex.: formatura diferente para estágio e para júnior/trainee).
4. **Envio**: só com autorização da pessoa usuária. Nunca digite senhas, CPF ou documentos; não passe por CAPTCHA; não crie contas nem aceite termos sem ela; não faça testes, entrevistas ou bate-papos de avaliação no lugar dela.
5. Requisito que não está no perfil → **pergunte** antes de gerar o currículo e grave a resposta no perfil.
6. **Projetos pessoais**: entram numa seção própria quando a vaga valoriza quem constrói e entrega (IA, dados, produto). Nas demais, servem de evidência. Nunca apresente um projeto como trabalho de uma entidade que não o usou e não cite métricas que o projeto não mediu.
7. Campo **"Portfólio"** (ou "site", "GitHub") → `portfolio` de `perfil/config.json`.
8. **Nome do arquivo do currículo**: sempre o `arquivo_cv` de `perfil/config.json` (sem nome de vaga, empresa ou versão). 1 página A4.
9. **Só vagas abertas.** Vaga encerrada não entra no registro.
10. **Localização, pretensão, diversidade**: siga a seção "Dados para formulários" do perfil.
11. **Guarde o currículo usado** em cada envio: `candidaturas/enviados/AAAA-MM-DD.md`.
12. **Nunca altere um campo que a pessoa preencheu.**

---

## Passo 0 — Buscar e filtrar vagas
Leia `config/busca.md` e `candidaturas/README.md`.
1. **Coletar**: para cada trilha, rode os termos nas fontes, na ordem de prioridade. Junte título, empresa, link, data, local/modalidade.
2. **Normalizar e deduplicar**: mesma empresa + mesmo cargo = uma vaga; prefira o link do ATS da empresa ao de agregadores.
3. **Pré-filtro pelo título/resumo**: descarte nível errado (pleno, sênior, lead…) sem abrir a página.
4. **Abrir cada vaga restante** e confirmar que as inscrições estão abertas; extraia a ficha do Passo 1.
5. **Filtros duros** de `config/busca.md`. Registre o motivo de cada descarte.
6. **Score** (Passo 4) para as que passaram; ordene.
7. **Relatório da triagem**:
   | # | Empresa | Cargo | Trilha | Local/modalidade | Score | Lacunas | Link |
   + "Descartadas: N (motivos agrupados)".
8. **Lacunas em lote**: junte numa única pergunta todas as habilidades ausentes das vagas com score ≥ 50 (sem repetir as já registradas no perfil).
9. Siga para os Passos 1–10 com as vagas de score ≥ 70 (e 50–69 cujas lacunas a pessoa confirmar), até o limite da rodada.
10. Registre **todas** as vagas avaliadas (inclusive descartadas) em `candidaturas/vistas.md` para não reavaliar na próxima rodada.

Se a rodada estiver rodando sem a pessoa presente (agendada): faça Passo 0 completo, gere currículos e respostas das vagas ≥ 70 sem lacunas, deixe as demais com as perguntas pendentes, e **não envie nada**.

## Passo 1 — Extrair a vaga
Monte uma ficha:
- Empresa, título, nível (estágio / júnior / trainee / outro), modalidade, local, prazo
- Requisitos obrigatórios (lista literal)
- Requisitos desejáveis (lista literal)
- Responsabilidades
- Palavras-chave técnicas (como aparecem no texto — ATS compara literal)
- Sinais de cultura: valores, tom do texto, "o que buscamos em você"

## Passo 2 — Pesquisar a cultura (obrigatório, com fonte)
Abra **pelo menos 2 fontes além da vaga**: página de carreiras/"sobre"/valores da empresa e uma notícia, post ou página de produto recente. Registre em `vaga.md`, cada item com o link de onde veio:
- **Produto/área**: o que a empresa vende, para quem, e o que este time faz (1–2 frases).
- **Valores literais**: 3–5 valores ou comportamentos com as palavras da própria empresa (ex.: "ownership", "frescobol", "cliente no centro").
- **Dor da vaga**: o problema que essa pessoa vai resolver, em uma frase.
- **Palavras-chave literais** da descrição (ATS compara texto exato).
- **Mapa de evidências** (tabela obrigatória):
  | Requisito ou valor da vaga | Evidência do perfil | Onde aparece (resumo / bullet / resposta) |
  Todo requisito obrigatório e todo valor listado precisa de uma linha. Se não houver evidência, vira lacuna (Passo 5) — nunca invente.

## Passo 3 — Classificar a trilha
Use a tabela "Trilhas" do perfil (cada trilha diz quando se aplica e o que vem primeiro no currículo). Vaga híbrida → combine trilhas e explique a escolha.

## Passo 4 — Score de fit (0–100)
| Critério | Peso |
|---------|------|
| Nível compatível (estágio, júnior, trainee) | 20 |
| Requisitos obrigatórios cobertos (proporção) | 35 |
| Requisitos desejáveis cobertos (proporção) | 10 |
| Área de interesse (ver perfil) | 20 |
| Cultura alinhada a algo que o perfil prova | 15 |
| Bônus de local (ver `config/busca.md`) | até +10 (teto final 100) |

- **≥ 70**: candidatar.
- **50–69**: candidatar se as lacunas forem habilidades a confirmar; avisar a pessoa.
- **< 50**: recomendar não candidatar e dizer por quê (a pessoa decide).
- Eliminatórios: exigência de anos de experiência muito acima, formação concluída antes da data possível, idioma que a pessoa não tem, local/modalidade incompatível.

## Passo 5 — Lacunas
Para cada requisito sem evidência no perfil:
1. Confira "Habilidades confirmadas" e "NÃO tem" no perfil.
2. Se não estiver em nenhuma, pergunte em lote, com nível sugerido:
   > "A vaga pede **React** e **SQL**. Você tem? Se sim, em que nível e onde usou (projeto, faculdade, trabalho)?"
3. Grave a resposta no perfil antes de seguir.

## Passo 6 — Base (reaproveitar)
Escreva `## Palavras-chave` no `vaga.md` e rode `python3 scripts/reaproveitar.py sugerir candidaturas/<vaga>/vaga.md --idioma pt|en --formatura AAAA`. REAPROVEITAR (≥80%): `--copiar` e pule para o Passo 8. ADAPTAR (60–79%): copie o `curriculo.json` indicado. NOVO: parta de `templates/curriculo.exemplo.json` preenchido com o perfil.

## Passo 7 — Escrever o currículo da vaga (`curriculo.json`)
Crie `candidaturas/<pasta-da-vaga>/curriculo.json` (formato de `templates/curriculo.exemplo.json`) e reescreva, no mínimo, o resumo, os bullets e as competências. O PDF é gerado a partir dele:
`python3 scripts/gerar_cv.py candidaturas/<pasta>/curriculo.json candidaturas/<pasta>/<arquivo_cv>`
- **Resumo (2–3 linhas)**: responde à "dor da vaga" com o que a pessoa já fez, usando 2–3 palavras-chave literais e o vocabulário dos valores. Sem nome da empresa/vaga. Proibido resumo genérico que serviria para qualquer empresa.
- **Ordem**: seções e bullets na ordem do que a vaga mais pede (ex.: vaga de produto → Product Design antes de Dev; trainee → liderança primeiro).
- **Bullets**: verbo + o que fez + ferramenta + para quem/resultado. Cada bullet deve servir a uma linha do mapa de evidências; corte os que não servem a nenhuma. Use os termos literais da vaga quando forem verdade.
- **Cultura visível**: para cada valor do mapa, pelo menos um bullet ou o resumo mostra o comportamento (ex.: "autonomia" → "conduzi de ponta a ponta…"; "colaboração com cliente" → "dailies e plannings direto com o cliente").
- **Competências**: primeiro as que a vaga pede e a pessoa tem, com o nome que a vaga usa.
- Projetos pessoais seguem a regra 6; liderança entra quando o perfil tiver.
- Idioma do currículo = idioma da vaga.

## Passo 8 — Validar (checklist, registrar o resultado em `vaga.md`)
- [ ] Nenhuma menção ao nome da vaga ou da empresa no currículo
- [ ] Toda afirmação rastreável ao perfil
- [ ] Datas conforme as regras do perfil
- [ ] Cobertura de palavras-chave obrigatórias ≥ 70% — liste as encontradas e as que faltaram (e por quê)
- [ ] Cada valor do mapa aparece no currículo ou nas respostas
- [ ] **Teste da troca**: se trocar a empresa por uma concorrente, o resumo e as respostas abertas ainda fazem o mesmo sentido? Se sim, estão genéricos — reescreva com detalhes desta vaga (produto, dor, valores).
- [ ] PDF de 1 página, sem erros de português

## Passo 9 — Formulário (`respostas.md`)
- Campos padrão: do perfil. Portfólio: `portfolio` de `perfil/config.json`.
- **Respostas abertas** (80–150 palavras cada, primeira pessoa, tom da empresa):
  1. Abra com o que conecta a pessoa ao problema/produto da empresa (sem citar o nome, a não ser que o campo peça).
  2. Uma história concreta do perfil (situação → o que fez → resultado), escolhida pelo mapa de evidências; projetos pessoais podem entrar aqui.
  3. Feche ligando a 1–2 valores da empresa com as palavras deles.
- "Por que a X?": pode citar a empresa e deve mencionar algo específico (produto, notícia, valor) com a fonte do Passo 2.
- Pretensão: média de mercado do cargo/empresa (Glassdoor/Indeed), com a fonte anotada. Diversidade e localização: perfil.

## Passo 10 — Registrar
Crie `candidaturas/AAAA-MM-DD_empresa_cargo/` com:
- `vaga.md` (ficha do Passo 1 + cultura do Passo 2 + score)
- `curriculo.json` e o PDF gerado
- `respostas.md` (formulário)
E acrescente uma linha em `candidaturas/README.md`:
`| data | empresa | cargo | trilha | score | status | link |`

Depois de gerar ou adaptar um currículo, rode `python3 scripts/reaproveitar.py indexar`.
