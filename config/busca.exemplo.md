# Configuração da busca de vagas (exemplo — copie para config/busca.md e edite)

> Edite este arquivo para mudar o que a busca procura. O algoritmo lê daqui a cada rodada.

## Filtros duros (vaga que não passa é descartada sem score)
- **Nível**: estágio, júnior, trainee, "early career", "recém-formado/a", "jovem talento". Descartar pleno, sênior, especialista, lead/tech lead, coordenação.
- **Publicação**: até **14 dias** atrás (ou sem data, mas com inscrições comprovadamente abertas).
- **Inscrições abertas**: abrir a página e confirmar. Descartar "vaga expirada", "inscrições encerradas", "indisponível".
- **Modalidade/local**: defina aqui (ex.: "remoto ou presencial em SP"). Use "Prioridade de local" para bônus.
- **Vagas no exterior**: só passam se o texto aceitar candidatura internacional, oferecer visto/relocation ou for remoto para o Brasil/LATAM; e o idioma exigido for inglês ou português.
- **Formação**: descartar estágio que exige curso específico que não seja Computação/TI/áreas correlatas **apenas** se o texto for excludente (ex.: "exclusivo para estudantes de Design"). "Design ou áreas correlatas" passa.
- **Formação concluída**: descartar vaga que exige formatura antes da data do perfil.
- **Experiência**: descartar exigência de 2+ anos na função.
- **Idioma**: descartar se exigir idioma que não seja português/inglês.
- **Duplicadas**: descartar se já estiver em `candidaturas/README.md` (mesma empresa + mesmo cargo, ou mesmo link).

## Termos de busca por trilha
- **DEV**: estágio desenvolvimento, estágio software, desenvolvedor júnior, desenvolvedora júnior, estágio backend, estágio full stack, estágio front-end, júnior Java, júnior Python, júnior React
- **IA**: estágio inteligência artificial, estágio IA, estágio machine learning, estágio ciência de dados, júnior IA, AI engineer júnior, estágio LLM, estágio IA generativa
- **DESIGN**: estágio product design, estágio UX, estágio UI/UX, product designer júnior, UX designer júnior, design engineer
- **TRAINEE (qualquer área)**: trainee 2027, programa de trainee inscrições abertas, trainee qualquer curso, trainee todas as áreas, trainee liderança, trainee gestão, trainee negócios, trainee tecnologia, trainee produto, trainee dados. Passa se aceitar o seu curso e a sua data de formatura.
- **ESTÁGIO em programas**: programa de estágio 2027 — a formatura exigida precisa incluir a sua.

## Fontes (em ordem de prioridade)
1. **Quadros de ATS das empresas-alvo** (dados estruturados, mais confiáveis):
   - Greenhouse: `https://boards-api.greenhouse.io/v1/boards/{empresa}/jobs?content=true`
   - Lever: `https://api.lever.co/v0/postings/{empresa}?mode=json`
   - Gupy: `https://{empresa}.gupy.io/` (páginas públicas de vagas)
2. **Busca web** com operadores, um termo por vez:
   - `site:gupy.io "{termo}"`
   - `site:job-boards.greenhouse.io "{termo}" Brasil`
   - `site:jobs.lever.co "{termo}" Brazil`
   - `site:linkedin.com/jobs "{termo}" Brasil`
   - `"{termo}" vaga 2026 OR 2027 inscrições abertas`
3. **Portais**: LinkedIn Vagas, Gupy Portal, Indeed, Vagas.com, Glassdoor, Programathor, Remotar, Trampos.
4. **Estágio/trainee**: Cia de Talentos, Across, Eureca, 99jobs, Estagiar, CIEE, Super Estágios, Nube.
5. **LinkedIn logado** (só no navegador, com a sua sessão): busca com filtros "Estágio/Assistente", "Últimos 7 dias", local/remoto.

## Empresas-alvo (opcional; a busca não se limita a elas)
| Empresa | ATS | Slug/URL |
|--------|-----|----------|
| _(preencher conforme interesse)_ | | |

## Prioridade de local (bônus no score, máx. +10)
1. Sua cidade (presencial, híbrido) ou remoto → **+10**
2. Seu estado → **+8**
3. Outros estados do Brasil → **+3**
4. Exterior com visto/relocation ou remoto internacional → **+3**
Em busca, rode os termos primeiro com a sua cidade e "remoto"; depois sem local; depois em inglês ("junior developer", "product design intern", "AI intern", "graduate program") para o exterior.

## Limites por rodada
- Até 40 vagas brutas coletadas, até 15 após filtros duros, até 5 currículos gerados.
- Ordem de prioridade em empate de score: defina (ex.: IA > DEV > DESIGN).
