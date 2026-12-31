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
| 2026-12-31 | commit `a300bea` (4ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **14 grupos de gafe** lendo mais fundo — fragmento órfão duplicado no template do índice, mecanismo (d) sem mapa de rejeição, checklist do auditor incondicional contra rejeição, destinos faltando em ramo rejeitado ((f)/(a)/(h)), placeholders da MEMORY sem destino determinístico, subcampo parcial e slug sem regra fechada, traços do IDENTITY fora da tabela de derivação, fusão por silêncio contra regra existente sem governo fechado, executor "conferido" sem teste imediato possível, superfície nova em arquivo local com destinos contraditórios, outbox sem normalização canônica nem sequência de versão fechada, português fora da lista de exceções técnicas no EN, ordem do guia manual quebrando a ordem canônica, e esta evidência sem amarrar versão ao commit nem log dos testes do script. |
| 2026-12-31 | versão atual (5ª correção estrutural, sobre `a300bea`) | executor + varredura mecânica interna de coerência | Correções aplicadas aos 14 grupos e varredura de fragmento duplicado/órfão, placeholder sem fonte, contradição prompt×docs×templates×script, ramo de rejeição de cada mecanismo (a)–(i) e exceção, e PT×EN. **Versão amarrada ao commit:** a versão desta página é a do commit HEAD de `main` que a contém — o hash exato é o HEAD lido no repositório, e o reteste frio deve citar esse hash; commit posterior que só atualize esta página não muda a versão testada, que continua sendo o commit de código imediatamente anterior a ele, citado no registro do reteste. **Reteste por agente frio independente pendente** — nenhum resultado é afirmado aqui antes dele. |

## Testes do script de coleta / Collection script tests

Log da rodada de 2026-12-31 (5ª correção, script inalterado desde
`a300bea` exceto docstring): 20 execuções locais registradas, nesta
ordem, com código de saída — base provisória/item novo (2), silêncio
(0), mudança detectada (2), silêncio após mudança (0), JSON lista no
topo (2), `arquivos` como texto (2), item número (2), item `null` (2),
chave desconhecida (2), JSON quebrado (2), URL com credencial embutida
(2, rejeitada sem imprimir a credencial, saída mascarada
`https://***@...`), `localhost` (2), IP privado (2), loopback (2),
host `.local` (2), esquema não-http (2), arquivo ausente (2), linha de
base estruturalmente errada (2, base corrompida preservada sem
sobrescrever), nova base após remover a corrompida (2) e silêncio
final (0). Nenhum código fora de 0/2; toda leitura que não aconteceu
saiu `FALHA ...` código 2.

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
