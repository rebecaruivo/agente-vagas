---
description: Rodada de busca sem interação (para agendar). Não pergunta nada e não envia nada.
---

Rodada automática de busca de vagas. Ninguém vai responder perguntas durante esta execução.

Leia @ALGORITMO.md, @perfil/perfil.md, @config/busca.md, @candidaturas/README.md e @candidaturas/vistas.md.

1. Execute o Passo 0 completo.
2. Para as vagas com score ≥ 70 **sem lacunas**, execute os Passos 1–8 e salve `vaga.md`, `curriculo.md` e `respostas.md` em `candidaturas/AAAA-MM-DD_empresa_cargo/`.
3. Não preencha nem envie nenhum formulário.
4. Atualize `candidaturas/vistas.md` (todas as vagas avaliadas) e `candidaturas/README.md` (status "pronta para enviar" ou "aguardando resposta").
5. Escreva o relatório em `candidaturas/relatorios/AAAA-MM-DD_HHMM.md` com:
   - tabela ranqueada das vagas aprovadas (empresa, cargo, trilha, local, score, link, pasta gerada);
   - vagas 50–69 ou com lacunas e as perguntas pendentes para a pessoa usuária, numa lista única;
   - descartes agrupados por motivo.
