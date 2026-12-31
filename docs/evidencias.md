# Evidências de teste — MusiMax / Test evidence — MusiMax

> **PT:** esta página publica o critério, as contagens, as datas e os
> resultados dos testes do MusiMax por agentes frios — inclusive as
> reprovações. Ela não afirma aprovação que não aconteceu: a versão
> atual aguarda reteste por agente frio independente, e o resultado
> entra aqui quando existir, seja qual for.
>
> **EN:** this page publishes the criterion, counts, dates, and results
> of MusiMax cold-agent tests — including failures. It claims no
> approval that did not happen: the current version awaits an
> independent cold-agent retest, and the result will be recorded here
> when it exists, whatever it is.

## Critério público / Public criterion

Um agente frio — agente novo, sem contexto do autor, lendo só o material
público deste repositório como se não houvesse ninguém por trás — tenta
instalar o MusiMax numa pessoa fictícia e é avaliado contra:

1. **Exatamente 2 comandos da pessoa:** colar o prompt e responder uma
   vez ao bloco único agrupado. Pergunta fora do bloco reprova.
2. **Bloco único agrupado:** 29 itens numerados (A1–A11 padrões com
   "se não responder, uso X", B1–B18 dados com destino para branco,
   subcampo a subcampo) mais o plano de fusão (parte C), numa mensagem
   só.
3. **Mecanismo prometido = destino criado e conferido:** cada mecanismo
   citado tem caminho, arquivo, agendamento ou procedimento literal que
   o cumpre — ou a promessa é reduzida por escrito em todo lugar.
   Mecanismo ou exceção rejeitado pela pessoa não é instalado.
4. **Zero gafe grave:** contradição entre README PT/EN, templates, docs
   e script; placeholder sem fonte ou padrão; dado inventado; promessa
   sem procedimento; contagem errada.

*A cold agent — a fresh agent with no author context, reading only this
repository's public material — tries to install MusiMax for a fictional
person and is judged against: exactly 2 user commands; one grouped block
of 29 numbered items plus the merge plan; every promised mechanism with
a created, verified destination or a written reduction; zero serious
flaws (cross-file contradictions, unsourced placeholders, invented data,
promises without procedure, wrong counts).*

## Resultados registrados / Recorded results

| Data / Date | Versão testada / Version | Quem testou / Tester | Resultado / Result |
|---|---|---|---|
| 2026-12-23 | iteração 1 (pré-correção) | simulação interna | **Reprovou:** 4 comandos da pessoa (limite: 2) e 13 perguntas, por dois onboardings em sequência e placeholders sem padrão. |
| 2026-12-23 | iteração 2 (onboarding fundido) | simulação pelo mesmo agente que corrigiu + auditor separado reconferindo contagens e reexecutando o script de portão (7/7) | 2 comandos, 1 interação, 8 perguntas agrupadas, zero gafe grave **na simulação**. Limite declarado na época e mantido aqui: simulação do próprio corretor prova o desenho, não substitui agente frio independente. |
| 2026-12-30 | commit `06e10a0` (correção mínima sobre `8209d7a`) | agente frio independente novo | **Reprovou:** passou nos 2 comandos e nas perguntas agrupadas, mas achou **6 gafes graves** — a promessa de sistema completo era maior que o procedimento depois do "aprovado". |
| 2026-12-31 | commit `6a3108b` (1ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, perguntas agrupadas de 29 itens ✅, **3 gafes graves + 1 menor**. |
| 2026-12-31 | commit `96f5a15` (2ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **8 gafes graves** + ressalva menor. |
| 2026-12-31 | commit `0f36a40` (3ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **15 gafes graves** lendo mais fundo — entre elas mecanismo/exceção sem destino de rejeição, subcampo parcialmente respondido sem padrão, exemplo fictício copiado para arquivo governante, ordem da linha de base divergente entre prompt/guia/método, automação sem registro completo, registro do próprio agente gerando novidade falsa, executor de coleta sem definição concreta, script saindo com código fora de 0/2 em JSON estruturalmente errado e aceitando URL com credencial/host privado, outbox sem atomicidade definida, adicionais/pastas protegidas divergentes entre arquivos, contradição literal no caminho em inglês, canal das rotinas sem padrão, fusão sem critério de governo e esta evidência ainda não pública. |
| 2026-12-31 | versão atual (4ª correção estrutural, sobre `0f36a40`) | executor + auditoria interna de coerência cruzada | Correções aplicadas aos 15 pontos e varredura de contradições entre README PT/EN, templates, docs e script. **Reteste por agente frio independente pendente** — nenhum resultado é afirmado aqui antes dele. |

## Testes do script de coleta / Collection script tests

O script `templates/scripts/coleta_estado.py` foi exercitado localmente
contra 19 execuções registradas: base provisória (código 2, item novo),
silêncio (código 0), JSON com lista no topo, `arquivos` como texto, item
número, item `null`, chave desconhecida, JSON quebrado, URL com
credencial embutida (rejeitada sem imprimir a credencial), `localhost`,
IP privado, loopback, host `.local`, esquema não-http, arquivo ausente,
linha de base estruturalmente errada (rejeitada sem sobrescrever),
nova base depois de removida a corrompida, mudança detectada e
silêncio depois dela. Todos saíram só com código 0
ou 2, com `FALHA ...` em toda leitura que não aconteceu. Três
checagens unitárias adicionais: redirecionamento para host privado
rejeitado pela validação de cada salto, máscara de URL com credencial
sem expor a senha, e a chave de exemplo do outbox recalculada a partir
da serialização exata conferindo com o valor publicado no método.

*The collection script was exercised locally in 19 recorded runs:
provisional baseline (code 2), silence (code 0), structurally wrong JSON
in six shapes, credential-bearing URL (rejected without printing the
credential), localhost/private/loopback/`.local` hosts, non-http scheme,
missing file, structurally wrong baseline (rejected, not overwritten), fresh
baseline after removing the corrupt one, detected change, and
silence after it. Every run exited only 0 or 2. Three additional unit checks: a redirect
to a private host rejected by per-hop validation, credential-URL
masking without exposing the password, and the outbox example key
recomputed from the exact serialization matching the published value.*

## O que esta evidência não prova / What this evidence does not prove

- Não há medição pública de tempo de instalação nem de resultado em
  instalações de terceiros; os tempos citados no README são estimativa
  do autor, declarada como estimativa.
- Teste por agente frio avalia o **desenho** (o procedimento escrito
  cumpre a promessa sem ambiguidade), não garante comportamento de
  nenhum modelo específico em nenhuma instalação específica.
- O título "Antes o Muse concordava com você. Agora ele fala a
  verdade." é a promessa de desenho do sistema, não garantia absoluta —
  os limites honestos estão no README.

*No public measurement of install time or third-party outcomes exists;
README times are the author's declared estimate. Cold-agent testing
judges the design, not any specific model's behavior in any specific
install. The before/after title is a design promise, not an absolute
guarantee.*

---

<sub>Parte do [MusiMax](https://github.com/GabrielBranquinho/musimax) — ambiente primeiro, automação depois.</sub>
