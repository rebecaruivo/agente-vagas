---
description: Revisa currículos e respostas já gerados, reforçando a adaptação à cultura e à descrição da vaga.
---

Leia @ALGORITMO.md (Passos 2, 7, 8 e 9), @perfil/perfil.md e @candidaturas/README.md.

Alvo: $ARGUMENTS (se vazio: todas as pastas em `candidaturas/` que ainda não foram enviadas).

Para cada pasta de vaga:
1. Reabra o link da vaga. Se estiver encerrada, marque no README e pule.
2. Refaça o Passo 2 com fontes (carreiras/valores + 1 fonte recente) e complete o **mapa de evidências** em `vaga.md`.
3. Crie ou reescreva `curriculo.json` (Passo 7) e gere o PDF da pasta com `scripts/gerar_cv.py`.
4. Reescreva `respostas.md` (Passo 9).
5. Rode o checklist do Passo 8, incluindo o **teste da troca**, e anote o resultado em `vaga.md`.
6. Não apague a versão anterior: renomeie para `respostas.v1.md` / `curriculo.v1.md`.

No fim, mostre uma tabela: vaga · cobertura de palavras-chave antes → depois · o que mudou no resumo · valores agora cobertos.
