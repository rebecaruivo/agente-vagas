---
description: Inscreve a pessoa usuária nas vagas prontas (ou na vaga passada como argumento) usando o navegador.
---

Você vai **enviar candidaturas de verdade** usando as ferramentas do MCP `navegador` (Playwright). A pessoa usuária autorizou o envio ao chamar este comando.

Leia antes: @PLATAFORMAS.md, @perfil/perfil.md, @candidaturas/README.md, @candidaturas/vistas.md.

Alvo: $ARGUMENTS
(Se vazio: todas as vagas com status "pronta para enviar" em `candidaturas/README.md`; se não houver, rode antes o Passo 0 do @ALGORITMO.md e escolha as de score ≥ 70 sem lacunas.)

Antes de tudo: rode a checagem do `/testar-navegador` (navegador abre e o LinkedIn está logado).

Para cada vaga:
1. Confira que não está em `candidaturas/README.md` como ENVIADA nem em `vistas.md`. Abra a página e confirme que está aberta.
2. Use o currículo **da vaga**: se a pasta não tiver `curriculo.json` com mapa de evidências em `vaga.md`, faça antes os Passos 2, 7, 8 e 9 do ALGORITMO. Gere o PDF:
   `python3 scripts/gerar_cv.py candidaturas/<pasta>/curriculo.json candidaturas/<pasta>/<arquivo_cv de perfil/config.json>`
   (use `.venv/bin/python` se o projeto tiver `.venv`). O nome do arquivo é sempre esse. Nunca envie uma variante genérica sem adaptar.
3. Abra o formulário e preencha seguindo @PLATAFORMAS.md. Anexe o PDF com a ferramenta de upload de arquivo do navegador, usando o caminho absoluto.
4. Respostas: só o que está no perfil. Localização exigida → mora no local. Pretensão → média de mercado. Diversidade → perfil. Campos abertos sem citar a empresa, a não ser que o campo peça.
5. Antes de clicar em enviar, tire um snapshot e confira todos os campos. Envie. Confirme a tela de sucesso.
6. Registre: linha em `candidaturas/README.md` (status ENVIADA + plataforma + variante) e currículo/respostas em `candidaturas/enviados/AAAA-MM-DD.md`.

Pare e chame a pessoa usuária (sem tentar contornar) quando aparecer:
- tela de login ou sessão expirada → peça para ela entrar na janela do navegador que está aberta e responder "pronto";
- CAPTCHA visível, código por e-mail/SMS, verificação em duas etapas;
- pedido de dados bancários, ou de CPF/RG/nascimento, criação de conta ou aceite de termos **quando a autorização correspondente em `perfil/config.json` estiver `false`** (endereço: use a regra do perfil);
- teste, entrevista ou bate-papo de avaliação.
Nunca digite senhas. Limite: no máximo 10 envios pelo LinkedIn por rodada.

Registre também em `candidaturas/relatorios/AAAA-MM-DD_inscricoes.md`. No fim, mostre uma tabela: empresa · cargo · plataforma · variante · resultado (enviada / parada e por quê).
