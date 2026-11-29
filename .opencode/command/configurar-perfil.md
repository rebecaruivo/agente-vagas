---
description: Configuração inicial — monta o seu perfil, a config e a busca a partir do seu currículo
---

Arquivo do currículo (opcional): $ARGUMENTS

1. Se houver um arquivo (PDF/DOCX) em $ARGUMENTS, leia. Senão, peça para a pessoa colar o currículo ou o link do LinkedIn.
2. Monte `perfil/perfil.md` seguindo exatamente as seções de @perfil/perfil.exemplo.md, só com o que está no currículo.
3. Faça, numa única mensagem, as perguntas que faltam:
   - áreas de interesse e níveis aceitos por área (estágio, júnior, trainee…);
   - cidades/modalidades aceitas e se topa mudar;
   - regras de datas (ex.: formatura diferente para estágio);
   - links (GitHub, portfólio), e-mail para inscrições;
   - projetos pessoais que podem aparecer e o papel em cada um;
   - competências que tem mas não estão no currículo, e as que NÃO tem;
   - como responder diversidade, pretensão e localização;
   - endereços (pode ser mais de um; qual é o principal) — preencha a tabela "Endereços";
   - se autoriza o agente a preencher CPF, RG/nascimento, aceitar termos de candidatura e criar contas (cada um separado; padrão: não). Se autorizar CPF/RG, peça os números e grave só em `perfil/perfil.md`.
4. Com as respostas, complete o perfil, crie `perfil/config.json` (formato de @perfil/config.exemplo.json; `arquivo_cv` = "Curriculo_<Nome>_<Sobrenome>.pdf", sem acentos) e `config/busca.md` (a partir de @config/busca.exemplo.md, com os termos das áreas dela).
5. Gere um currículo-base em `curriculos/base.json` (formato de @templates/curriculo.exemplo.json) e o PDF com `python3 scripts/gerar_cv.py`, para a pessoa conferir.
6. Mostre um resumo do que foi configurado e o que ficou pendente. Não invente nada.
