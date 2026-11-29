# Agente de candidaturas a vagas (opencode)

Um agente para o [opencode](https://opencode.ai) que busca vagas, dá nota para cada uma conforme o seu perfil, adapta o currículo (1 página, PDF), prepara as respostas do formulário e, se você autorizar, envia a inscrição pelo navegador.

Ele **nunca inventa** experiência ou competência: tudo sai do seu `perfil/perfil.md`. Se a vaga pede algo que não está lá, ele pergunta.

## O que você precisa
- [opencode](https://opencode.ai) instalado e um modelo configurado
- Python 3.11+ com `reportlab` (`pip install reportlab`)
- Node.js 18+ (para o navegador automatizado, `@playwright/mcp`, que o opencode baixa sozinho)

## Primeiro uso (5 minutos)
1. Clone o repositório e abra a pasta no terminal.
2. Rode `opencode` e digite:
   ```
   /configurar-perfil caminho/do/seu-curriculo.pdf
   ```
   Ele lê o seu currículo, faz algumas perguntas (áreas, níveis, cidades, regras de datas, links) e cria:
   - `perfil/perfil.md`: a fonte de verdade sobre você;
   - `perfil/config.json`: nome do arquivo do currículo, e-mail, portfólio;
   - `config/busca.md`: termos, filtros e prioridades da busca;
   - `curriculos/base.json` e o PDF para você conferir.
3. Rode `/testar-navegador`. Na janela que abrir, **entre você mesmo** no LinkedIn e nos sites que usar. O agente nunca digita senha, e a sessão fica salva em `.navegador-perfil/`.

Esses arquivos ficam **só no seu computador**: o `.gitignore` impede que perfil, configuração, currículos e candidaturas subam para o repositório.

## Uso diário
| Comando | O que faz |
|---|---|
| `/buscar` | Busca vagas, filtra, dá nota, pergunta as lacunas e prepara currículo e respostas |
| `/vaga <link>` | Faz o mesmo para uma vaga específica |
| `/triagem <links>` | Só ranqueia várias vagas |
| `/inscrever` | Envia as vagas prontas pelo navegador e para quando precisa de você (login, CPF, termos, testes) |
| `/revisar` | Melhora currículos e respostas já gerados |
| `/rodada-auto` | Rodada sem perguntas, para agendar (`scripts/rodada.sh` ou `scripts/rodada.ps1`). Prepara, mas não envia |

## Como funciona
- `ALGORITMO.md`: o passo a passo (busca → ficha da vaga → cultura da empresa → trilha → nota → lacunas → currículo → checklist → formulário → registro).
- `PLATAFORMAS.md`: como preencher LinkedIn, Ashby, Greenhouse, Lever, Gupy etc.
- `scripts/gerar_cv.py`: gera o PDF de 1 página a partir de um JSON (`templates/curriculo.exemplo.json`).
- `scripts/reaproveitar.py`: antes de escrever um currículo novo, procura um já feito que cubra as palavras-chave da vaga. Com 80% ou mais, reaproveita. Entre 60% e 79%, adapta. Abaixo de 60%, cria do zero.
- `candidaturas/<data>_<empresa>_<cargo>/`: ficha da vaga, currículo e respostas de cada candidatura (local, fora do git).

## Regras de segurança (em `AGENTS.md`)
- Só afirma o que está no seu perfil.
- Não cita a empresa no currículo.
- Não digita senha nem documentos, não resolve CAPTCHA, não cria conta e não aceita termos sem o seu OK.
- Não faz testes nem entrevistas por você.
- Não mexe em campo que você preencheu.

## Personalizar
- **Busca:** edite `config/busca.md` (termos, fontes, filtros, bônus de local, limites por rodada).
- **Regras pessoais** (datas, trilhas, o que entra no currículo): edite `perfil/perfil.md`.
- **Visual do currículo:** edite `scripts/gerar_cv.py`.
