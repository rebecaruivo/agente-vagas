# Como preencher cada plataforma

## Login (feito uma vez, pela pessoa usuária)
O navegador do opencode usa o perfil `.navegador-perfil/`, que guarda cookies. Na primeira vez, peça à pessoa usuária para entrar nas contas na janela aberta: LinkedIn, Gupy, Ada etc. Depois as sessões continuam valendo. O agente nunca digita senha.

## LinkedIn (só "Candidatura simplificada")
- Busca: `https://www.linkedin.com/jobs/search-results/?keywords=<termo>&f_TPR=r2592000&f_AL=true` (últimos 30 dias, simplificada). Abrir vaga em `/jobs/view/<id>/`.
- Etapas: contato → currículo → perguntas → revisão. Em "Currículo", clique "Carregar currículo" e anexe o PDF; o mais recente fica no topo e selecionado.
- Pretensão: só números (ex.: 2000). O erro "Valor inválido" some ao sair do campo.
- Anos de experiência: a verdade (0 se não tem). Yes/No: clique no texto "Yes".
- O aviso "Upload concluído" cobre os botões: feche.
- Na revisão, **desmarque "Seguir a empresa"** e clique "Enviar candidatura". Sucesso: texto "Candidatura enviada".

## Ashby (jobs.ashbyhq.com)
- Formulário em `/<empresa>/<id>/application`. Currículo no campo "Currículo/Resume" (`_systemfield_resume`).
- Cidade e "como soube" são combobox: digitar e clicar na opção. Radios/checkboxes: clicar no rótulo.
- Sucesso: "Sua candidatura foi enviada com sucesso" / "Success".

## Greenhouse (job-boards.greenhouse.io)
- Selects são menus (clicar e escolher a opção).
- País/telefone: abrir o seletor de país, escolher "Brasil +55", depois clicar no telefone e digitar.
- Sucesso: URL `/confirmation`.

## Lever (jobs.lever.co)
- Formulário em `/<empresa>/<id>/apply`. Depois do upload o Lever lê o currículo e pode sobrescrever campos — confira antes de enviar. Sucesso: URL `/thanks`.

## Gupy
- Em navegador automatizado o app de candidatura costuma ficar em branco. Tente uma vez; se ficar em branco, deixe a vaga "pronta para enviar" para a pessoa usuária.

## Login uma vez, vale para as próximas
O navegador (MCP Playwright) usa o perfil persistente `.navegador-perfil/`: cookies e sessões ficam salvos entre rodadas. Quando um site pedir login, o agente para, a pessoa entra na janela aberta e responde "pronto"; nas próximas vagas daquele site a sessão já está ativa (até expirar).

## Endereço, CPF e termos
- Endereço: regra da seção "Endereços" do perfil. CEP costuma autocompletar rua e bairro: confira.
- CPF/RG/nascimento e termos: só com `autorizacoes` em `perfil/config.json`.

## Sites próprios
- Se pedir criação de conta, código por e-mail ou aceite de termos: parar e chamar a pessoa usuária.

## Dicas extras
- **Combobox/react-select (Greenhouse, Ashby):** as opções só existem com o menu aberto. Foque o campo, digite parte do texto e aperte Enter. Depois confira o valor do campo antes de seguir.
- **Ashby – data de formatura:** digite `MM/DD/AAAA` (ex.: `12/15/2027`) e Enter. Telefone é campo numérico (só dígitos, com 55). Yes/No são botões. Semestre: calcule a partir do início do curso no perfil.
- **Consentimento de privacidade / "I agree":** é aceite de termos → peça o OK da pessoa usuária uma vez por rodada antes de marcar.
- **Pergunta pessoal** ("algo que não está no currículo", hobbies): não invente. Use só o que está no perfil; se não houver, pare e pergunte.
- **Indicação:** pergunte à pessoa usuária. Se a pessoa já marcou, não mexa.
- **Academia do Universitário (Grupo OLX e outros):** login da pessoa; perfil pede CPF/RG/nascimento → a pessoa preenche. Currículo em /profile/ai (a IA lê o PDF e preenche o perfil — revise).
- **Vagas somem em horas** e às vezes são republicadas com outro código: antes de marcar como encerrada, olhe a lista de vagas da empresa.
- **Sites menores (InHire, Sólides, Recrut.AI, Across, TalentApply):** tente com o navegador; se pedir criação de conta, código por e-mail ou aceite de termos, pare e chame a pessoa usuária.
