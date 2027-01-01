# Evidências de teste — MusiMax / Test evidence — MusiMax

> **PT:** esta página publica o critério, as contagens, as datas e os
> resultados dos testes do MusiMax por agentes frios — inclusive as
> reprovações. Ela não afirma aprovação que não aconteceu: a versão
> atual (correção de legibilidade e formato de 2027-01-01) foi
> publicada **sem** reteste frio executável aprovado — o reteste foi
> bloqueado pelo sistema de segurança três vezes seguidas, mesmo com
> autorização expressa do autor, e a publicação aconteceu por decisão
> registrada do autor aceitando a prova existente, com a exceção
> registrada nesta página (seção "Correção de legibilidade e exceção
> registrada"). Se um reteste frio executável acontecer, o resultado
> entra aqui, seja qual for.
>
> **EN:** this page publishes the criterion, counts, dates, and results
> of MusiMax cold-agent tests — including failures. It claims no
> approval that did not happen: the current version (the 2027-01-01
> readability and format fix) was published **without** an approved
> executable cold-agent retest — the retest was blocked by the safety
> system three times in a row, even with the author's express
> authorization, and publication happened by the author's recorded
> decision accepting the existing proof, with the exception recorded
> on this page (section "Readability fix and recorded exception").
> If an executable cold-agent retest happens, its result will be
> recorded here, whatever it is.

## Critério público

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

## Public criterion

A cold agent — a fresh agent with no author context, reading only this
repository's public material as if nobody were behind it — tries to
install MusiMax for a fictional person and is judged against:

1. **Exactly 2 commands from the person:** paste the prompt and answer
   the single grouped block once. A question outside the block fails.
2. **One grouped block:** 29 numbered items (A1–A11 defaults with
   "if you don't answer, I use X", B1–B18 data with a destination for
   blanks, subfield by subfield) plus the merge plan (part C), in a
   single message.
3. **Promised mechanism = created, verified destination:** every cited
   mechanism has a literal path, file, schedule, or procedure that
   fulfills it — or the promise is reduced in writing everywhere. A
   mechanism or exception the person rejects is not installed.
4. **Zero serious flaws:** contradiction between the PT/EN READMEs,
   templates, docs, and script; a placeholder with no source or
   default; invented data; a promise with no procedure; a wrong count.

**Lista única de exceções técnicas (critério único do idioma, a mesma no cabeçalho do prompt PT/EN,
nos arquivos do passo 1 e no auditor) / Single list of technical exceptions (the one language
criterion, the same in the PT/EN prompt header, in the step-1 files, and in the auditor):**
`SOUL.md`, `IDENTITY.md`, `MEMORY.md`, `AGENTS.md`, `ESTADO-FRENTE.md`, `OUTBOX.md`,
`INDICE-ESTADO.md`, `metodo-operacional.md`, `agente-de-especificacao.md`, `como-funciona-junto.md`,
`instalacao-e-primeira-semana.md`, `evidencias.md`, `musimax-estado/`, `INDICE.md`,
`frentes/<slug>/ESTADO.md`, `metodo/`, `coerencia/ROTEIRO.md`, `auditorias/`, `evidencias/`,
`outbox.md`, `superficies.json`, `scripts/coleta_estado.py`, `scripts/coleta-config.json`,
`estado-coleta.json`, `estado-coleta.json.pendente.json`, `estado-coleta.json.lock/`,
`coleta-disparos.log`, `INVENTARIO.md`, `automacoes/<slug>/CONFIG.md`, `outbox.lock/`,
`outbox.lock.recuperacao-<AAAAMMDDTHHMMSS>-<executor-sanitizado>-<sufixo>/`, `musimax-metodo/`,
`musimax-auditorias/`, `musimax-evidencias/`, `musimax-dados-aprovados.md`,
`backup-antes-do-musimax-AAAA-MM-DD/`, `rotina-monitoramento.md`,
`coerencia/rotina-auditoria-mensal.md`, `evidencias-teste/arquivo-teste-executor.md`, `dono.txt`,
`frente-<n>`, `instalacao-musimax`, `automacao-<posição>`, `"arquivos"`, `"urls"`,
`musimax-monitoramento-diario`, `musimax-auditoria-coerencia-mensal`, `musimax-coleta-diaria`,
`musimax-automacao-<slug>`, `musimax-vigia-<slug>`, `trabalho`, `formacao`, `objetivos`, `projetos`,
`como-aprende`, `estudos`, `financas`, `familia-saude-valores`, `equipamentos`, `conteudo-publico`,
`automacoes`, `superficies`, `base`, `raiz_estado`, `log`, `fuso`, `--superficies`, `--base`,
`--raiz-estado`, `--log`, `--fuso`, `--config`, `--confirmar-base`, `--restabelecer`, `--proprio`,
`SEM_NOVIDADE`, `NOVIDADE`, `FALHA`, `BASE_CONFIRMADA`, `BASE_RESTABELECIDA`, `reason=`, `item=`,
`detail=`, `tz=`, `mode=`, `exit=`, `output=`, `file:`, `url:` e os valores do script para esse
campo, mais os valores neutros de mode=/reason= enumerados na docstring do script e o campo token=
do dono.txt (exceção técnica declarada, fora da contagem de tokens; glosa traduzível, fora dos
tokens), `PENDENTE`, `EXECUTANDO`, `CONFIRMADO`, `INCERTO`, `acao`, `alvo`, `conteudo_sha256`,
`discriminador`, `frente`, `"não informado"`, `.corrompido-<data>`, `unico`, `"atual"`,
`"removidos"`, `chave`, `versao_esperada`, `criado_em`, `heartbeat`, `executor`, `pid=`, `start=`,
`heartbeat=` — mais os nomes de placeholder entre chaves duplas, a docstring bilíngue do script e os
comentários e as docstrings internas em português do script copiado verbatim
(`scripts/coleta_estado.py` não se traduz na instalação em outro idioma: traduzir o código quebraria
a cópia conferida e monitorada por hash; a exceção cobre só comentários e docstrings internas, nunca
saída, log nem nome de campo, que seguem os tokens neutros desta lista). Fora dessa lista, de dado
citado da pessoa e de nome próprio/URL, português restante em instalação em outro idioma é defeito;
item da lista traduzido ou apagado também é defeito. / **Single technical-exceptions list (the
single language criterion, the same in the PT/EN prompt header, in the step-1 files, and in the
auditor):** the item-by-item list above, plus double-brace placeholder names, the script's bilingual
docstring, and the Portuguese comments and internal docstrings of the verbatim-copied script
(`scripts/coleta_estado.py` is not translated in an install in another language: translating the
code would break the hash-checked, monitored copy; the exception covers only comments and internal
docstrings, never output, log, or field names, which follow the neutral tokens in this list).

## Resultados registrados

| Data | Versão testada | Quem testou | Resultado |
|---|---|---|---|
| 2026-12-23 | iteração 1 (pré-correção) | simulação interna | **Reprovou:** 4 comandos da pessoa (limite: 2) e 13 perguntas, por dois onboardings em sequência e placeholders sem padrão. |
| 2026-12-23 | iteração 2 (onboarding fundido) | simulação pelo mesmo agente que corrigiu + auditor separado reconferindo contagens e reexecutando o script de portão (7/7) | 2 comandos, 1 interação, 8 perguntas agrupadas, zero gafe grave **na simulação**. Limite declarado na época e mantido aqui: simulação do próprio corretor prova o desenho, não substitui agente frio independente. |
| 2026-12-30 | commit `06e10a0` (correção mínima sobre `8209d7a`) | agente frio independente novo | **Reprovou:** passou nos 2 comandos e nas perguntas agrupadas, mas achou **6 gafes graves** — a promessa de sistema completo era maior que o procedimento depois do "aprovado". |
| 2026-12-31 | commit `6a3108b` (1ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, perguntas agrupadas de 29 itens ✅, **3 gafes graves + 1 menor**. |
| 2026-12-31 | commit `96f5a15` (2ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **8 gafes graves** + ressalva menor. |
| 2026-12-31 | commit `0f36a40` (3ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **15 gafes graves** lendo mais fundo — entre elas mecanismo/exceção sem destino de rejeição, subcampo parcialmente respondido sem padrão, exemplo fictício copiado para arquivo governante, ordem da linha de base divergente entre prompt/guia/método, automação sem registro completo, registro do próprio agente gerando novidade falsa, executor de coleta sem definição concreta, script saindo com código fora de 0/2 em JSON estruturalmente errado e aceitando URL com credencial/host privado, outbox sem atomicidade definida, adicionais/pastas protegidas divergentes entre arquivos, contradição literal no caminho em inglês, canal das rotinas sem padrão, fusão sem critério de governo e esta evidência ainda não pública. |
| 2026-12-31 | commit `a300bea` (4ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **14 grupos de gafe** lendo mais fundo — fragmento órfão duplicado no template do índice, mecanismo (d) sem mapa de rejeição, checklist do auditor incondicional contra rejeição, destinos faltando em ramo rejeitado ((f)/(a)/(h)), placeholders da MEMORY sem destino determinístico, subcampo parcial e slug sem regra fechada, traços do IDENTITY fora da tabela de derivação, fusão por silêncio contra regra existente sem governo fechado, executor "conferido" sem teste imediato possível, superfície nova em arquivo local com destinos contraditórios, outbox sem normalização canônica nem sequência de versão fechada, português fora da lista de exceções técnicas no EN, ordem do guia manual quebrando a ordem canônica, e esta evidência sem amarrar versão ao commit nem log dos testes do script. |
| 2026-12-31 | commit `27d6ca8` (5ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **10 grupos de gafe** — (1) tema respondido sem slug/ponteiro de Detail File (B13/B15/B6/B10/B14); (2) executor em conferência pendente sem log do disparo silencioso, evidência de promoção, remoção da rotina de despertar nem agendamento vigente único nomeado; (3) trava órfã do outbox sem procedimento de gravar INCERTO e remover a trava com executor/versão; (4) subcampo parcial sem destino fechado (B7 prazo sem objetivo, B15 sem conta, pendência B8/B9 sub-subcampo a sub-subcampo, B1 nome em branco com resíduo de vírgula na MEMORY); (5) slug reservado instalacao-musimax e colisão automação×frente sem regra determinística; (6) fusão sem desfecho único para traço/emoji do IDENTITY existente × B2 em branco e inventário/backup/plano sem o estado existente (musimax-estado, outbox, fichas, superficies.json, roteiro, agendamentos de mesmo nome); (7) rejeitar o auditor (f) sem mapa completo das regras 2, 12, 14 e 16 do AGENTS, com risco de quebrar (b)/(e) em silêncio; (8) corrigir no B16 só o superficies.json ou só o local de estado sem script configurável nem propagação executável testada; (9) auditor cobrando zero placeholder entre chaves duplas contra a notação de exemplo instalada com chaves duplas nos docs; (10) contagens do script 20×19 sem rótulo de rodada e EN sem tradução completa. |
| 2026-12-31 | commit `09b0d4e` (6ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **20 grupos de gafe** lendo mais fundo — parcial de B2 sem desfecho único, mecanismo rejeitado vazando em AGENTS/especificação/SOUL/ficha, correção parcial sem propagação fechada, destinos do script sem nome corrigível, estado corrompido sem fusão fechada, silêncio × regra/agendamento existente sem valor governante único, pasta protegida igual a destino, limite de frentes/slug/automações, URL com token em texto puro, script sem log de erro/fuso/concorrência e absorvendo novidade antes do relatório, executor sem teste negativo, cobertura de monitoramento inexata, outbox sem discriminador de repetição, auditor físico sem trava de segurança, EN incompleto, manual com notação errada, duplicações na MEMORY, evidência sem log bruto, formatos abertos e plataforma sem procedimento de pendência. |
| 2026-12-31 | commit `2e1651d` (7ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **11 grupos de gafe** — (1) cobertura de superfícies contraditória entre índice, como-funciona-junto e README; (2) chave do outbox com serialização divergente entre AGENTS, OUTBOX e método (discriminador ausente no AGENTS, normalização do alvo contraditória); (3) mecanismo rejeitado vazando no cabeçalho e nas regras 1/12 do AGENTS, no SOUL 14.4/14.5 e nas automações da MEMORY, sem mapa de remoção determinístico em todo template; (4) script aceitando segredo em query `auth`/`key` e afins, gravável em base/pendente/log; (5) config/superficies vazio ou incompleto virando silêncio falso, destino padrão, sem log ou com fuso local; (6) linha de base sem procedimento fechado (primeira execução, teste do executor sem `--confirmar-base` intercalado, silêncio sem chegar ao literal SEM_NOVIDADE); (7) B16 corrigindo só o local de estado sem regra para os destinos aninhados; (8) automação do passo 6 sem CONFIG/Detail File na cobertura exata de superficies; (9) log bruto de evidência divergente da saída real do script e versão sem amarrar ao commit reprovado; (10) trava do outbox sem quem/quando renova o heartbeat nem janela 5–15 definida; (11) aprovação parcial sem procedimento determinístico de dependências A×B. Complemento do auditor da 7ª: duplicações adjacentes (especificação, como-funciona-junto, método), frases coladas (AGENTS, SOUL, docstring do script) e ZIP prometendo 17 arquivos com social-preview.png contra árvore pública de 16 sem o PNG. |
| 2026-12-31 | commit `53d9ab9` (8ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **3 grupos de gafe** — (1) fuso não informado sem ramo fechado em config/script/base/passo 4.7/passo 6.5/auditor, com risco de UTC inventado ou FALHA permanente e mecanismo (c) sem destino executável nem pendência coerente em todo lugar; (2) aprovação só de B sem destino de registro fechado, sem deixar claro que nenhum template/mecanismo/exceção/tabela de A é instalado e quais arquivos são escrevíveis; (3) idioma corrigido no caminho PT sem lista de exceções técnicas item a item no prompt PT e nos arquivos do passo 1, auditor sem critério único, e demo EN com a fórmula de superficies.json incompleta. |
| 2026-12-31 | commit `62128a1` (9ª correção estrutural, sobre `53d9ab9`) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **3 grupos de gafe** — (1) aprovação só A / A+B parcial sem mapa determinístico dos arquivos governantes: branco de item B não aprovado podia ser aplicado (adicional/pasta/nome inventados ou declarados ausentes, seção apagada) sem seção pendente nomeada nem variante do auditor com zero placeholder; (2) idioma corrigido com frase de parada sem equivalente aprovável dentro dos 2 comandos (texto exato gerado sem aprovação ou pergunta extra) e, no EN, idioma da resposta desconhecido sem ramo fechado no A3/A5; (3) lista técnica sem crases/código em superfícies renderizadas (evidências e manual EN), com `<slug>` e afins invisíveis na renderização do GitHub, e sem ressalva nomeada para Python/shell ausente. Correções que essa versão tinha aplicado aos 3 grupos anteriores: ramo sem fuso governante com config fuso="não informado" literal aceito pelo script (coleta/base provisória/base final/teste de silêncio executáveis, log sem deslocamento, nunca UTC nem FALHA permanente, rotinas pendentes de fuso declaradas); ramo sem A aprovado com único arquivo escrevível ~/workspace/musimax-dados-aprovados.md e nenhum template/mecanismo/exceção/tabela/fusão instalado; lista única de exceções técnicas item a item no prompt PT e EN, nos arquivos do passo 1 e no critério único do auditor, e demo PT/EN com a fórmula completa de superficies.json. Mantidos 2 comandos, bloco de 29 itens, formato viral, sanitização, sem gasto, sem reescrever histórico, ZIP com 16 arquivos de texto sem social-preview.png e convite único no rodapé de cada README. **Versão amarrada ao commit:** o hash exato é o HEAD de `main` que contém esta página, lido no repositório, filho direto do commit reprovado `53d9ab9`; commit posterior que só atualize esta página (só-evidência) não muda a versão testada, que continua o commit imediatamente anterior, citado pelo hash no registro do reteste — verificável no histórico público. **Reteste por agente frio independente pendente** — nenhum resultado é afirmado antes dele, e o executor não fez reteste. |
| 2026-12-31 | commit `861c6d2` (10ª correção estrutural, sobre `62128a1`) | executor + varredura mecânica de renderização/duplicação/contradição | Correções aplicadas aos 3 grupos acima: mapa determinístico só A / A+B parcial nos arquivos governantes (item B aprovado em branco usa o destino de branco; item B não aprovado nunca usa branco nem valor presumido, fica seção pendente nomeada por item, sem adicional/pasta/nome inventados e sem seção apagada; auditor com variante pendente e zero placeholder também nas seções pendentes); idioma corrigido com regra aprovável da frase de parada dentro dos 2 comandos (frase exata da pessoa, equivalente literal aprovado pela regra do A3, ou seção pendente nomeada sem equivalente inequívoco; sem texto exato sem aprovação e sem pergunta extra) e EN com ramo fechado para idioma da resposta desconhecido (inglês do prompt e `STOP EVERYTHING` governam sem correção expressa); lista técnica única com crases/código item a item em todas as superfícies (prompt, arquivos do passo 1, evidências, manual PT/EN e critério do auditor, lista idêntica), `<slug>` e afins visíveis na renderização, e ramo sem Python/shell nomeado (script/config instalados, coleta/base/silêncio não executados nem alegados, pendência nomeada, auditor sem reprovar pela execução ausente). **Reteste por agente frio independente pendente** — o executor não retestou a própria correção. **Reprovou no reteste frio:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **3 grupos de gafe** — (1) comando exato paramétrico sem `--fuso` em A7/A8/passo 5/B16/6.5/manual dos READMEs PT/EN (quatro destinos enumerados onde o script exige cinco); (2) método operacional dizendo criar instrução `rotina-*.md` sem fuso informado e, na frase seguinte, não criar sem fuso governante; (3) esta página sem amarração citável da versão atual (linha da 10ª sem hash e sem procedimento verificável de commit só-evidência). Menores: frase truncada no como-funciona-junto, tabela manual EN do B15 incompleta para contas em branco com outro subcampo, A1 EN sem a frase de colisão com exceção/pasta do PT, e script sem declarar o limite de DNS rebinding na checagem de host nem limpar o pendente antigo no restabelecimento com sucesso. |
| 2026-12-31 | commit `37ced41` (11ª correção estrutural, sobre `861c6d2`) | executor + varredura mecânica de enumeração de parâmetros/contradição | Correções aplicadas aos 3 grupos e menores acima: comando exato paramétrico com os cinco destinos em toda enumeração (--superficies, --base, --raiz-estado, --log, --fuso ou --config com as cinco chaves superficies/base/raiz_estado/log/fuso) nos READMEs PT/EN (A7/A8/passo 5/B16/6.5/manual), docs e templates, comando literal testado executando (rodada da 11ª correção abaixo); uma verdade só para `rotina-*.md` sem fuso governante, igual ao passo 5 do prompt (não cria nessa instalação, nem se também faltar suporte a agendamento; a instrução só nasce com fuso governante e sem suporte a agendamento) no método, no guia e no como-funciona-junto; frase truncada recomposta, tabela manual EN do B15 com o destino completo de contas em branco com outro subcampo respondido, A1 EN com a frase de colisão com exceção aprovada/pasta protegida igual ao PT, script declarando o limite de DNS rebinding (validação resolve e a conexão resolve de novo; sem garantia contra rebinding com TTL zero) e restabelecimento com sucesso apagando o arquivo pendente antigo. **Amarração da versão atual, citável sem hash errado:** o commit de correção é `37ced416e147e9379d4f81b4c271a3e5a505affc`, filho direto do reprovado `861c6d2` em `main`; esta linha com o hash exato foi registrada pelo commit só-evidência seguinte, que tocou **somente** `docs/evidencias.md` — um commit não contém o próprio hash, por isso o hash citado é o do commit de correção, lido do histórico e nunca presumido. **Procedimento só-evidência verificável:** o commit só-evidência não muda material testado nenhum — a conferência é o diff dele, um arquivo só — e a versão a retestar é o hash citado, não o HEAD só-evidência. Após o reteste, o resultado entra citando esse mesmo hash pelo mesmo procedimento. Se um commit tocar qualquer outro arquivo, não é só-evidência: é versão nova, com linha própria. **Reteste por agente frio independente pendente** — o executor não retestou a própria correção. |
| 2026-12-31 | commit `37ced41` (11ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **9 grupos de gafe** — (1) guia com o formato de placeholder em chaves duplas como exemplo contra o zero literal instalado, sem substituição determinística conferida por contagem; (2) só A com B2/B7/B8 não aprovados sem destino fechado dos placeholders do IDENTITY/SOUL, com risco de aplicar destino de branco; (3) ramo sem Python/shell prometendo novidade sem linha de base e sem condicionar a (c)/(a) rejeitados nem aos destinos de pendência existentes; (4) agendamento existente de mesmo nome com definição diferente sem desfecho atualizar×preservar, com comando velho podendo monitorar destino antigo contra o valor governante aprovado; (5) rejeitar exceção sem remover/declarar restrições sinônimas em B5/B15/B17/A5, sem precedência entre rejeição expressa e silêncio; (6) script sem destinos derivados da base distintos (pendente/trava), sem barrar arquivo monitorado autorreferente e com ZoneInfo sem tzdata virando FALHA permanente para fuso válido; (7) demonstração PT/EN com destinos incompletos (backup/inventário, estado-coleta, log, Detail File de automações); (8) tabela manual/guia com subcampos de B5–B7, B11–B13 e B15 (conta em branco com outro subcampo respondido) divergindo do prompt; (9) trava órfã sem dono/heartbeat sem critério mtime/espera de recuperação sem roubar trava viva. |
| 2026-12-31 | commit `96aa753` (12ª correção estrutural, sobre `37ced41`) | executor + varredura mecânica de guardrails/contradição | Correções aplicadas aos 9 grupos acima: (1) notação de exemplo só `‹ASSIM›` sem chaves duplas em guia/README PT/EN e substituição determinística de placeholder com varredura de contagem zero registrada (valor governante, seção pendente nomeada ou linha/seção apagada pelo destino fechado); (2) só A com B2/B7/B8 não aprovados com destino fechado de cada placeholder do IDENTITY/SOUL como seção pendente nomeada, sem destino de branco aplicado; (3) ramo sem Python/shell condicionado a (c) vigente (exige (a)), novidade sem base nunca prometida (referência manual inicial declarada) e pendência só em destino existente; (4) agendamento existente de mesmo nome atualizado no lugar para o valor governante aprovado executável, sem comando velho monitorando destino antigo nem duplicação, ou pendência exata declarada; (5) exceção rejeitada removendo restrição sinônima de padrão/silêncio em B5/B15/B17/A5 e restrição expressa da pessoa declarada como regra escopada, com precedência rejeição expressa × silêncio; (6) script com destinos derivados da base distintos, arquivo monitorado autorreferente e log autorreferente como FALHA código 2, e fuso IANA válido sem tzdata no ramo nomeado sem-tzdata sem FALHA permanente (rodada da 12ª abaixo, 14 execuções locais, só códigos 0/2); (7) demonstração PT/EN com destinos completos (backup/inventário, os 4 docs de metodo/, estado-coleta, log, Detail Files de projetos e automações); (8) tabela do guia e tabela manual EN com subcampos de B5, B6, B7, B11, B12, B13 e B15 conta em branco iguais ao prompt; (9) trava órfã sem dono/heartbeat com critério mtime+espera e recuperação sem roubar trava viva, no outbox, no método e no auditor. **Amarração da versão atual:** o commit de correção é `96aa753215ee7647fe4d7f14aa24603035f9c44f`, filho direto de `d483217` (HEAD só-evidência da 11ª) na `main`; esta linha com o hash exato foi registrada pelo commit só-evidência seguinte, tocando somente `docs/evidencias.md` — a versão a retestar é `96aa753`, não o HEAD só-evidência. **Reteste de agente frio independente pendente** — o executor não retestou a própria correção. |
| 2026-12-31 | commit `96aa753` (12ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **7 grupos de gafe** — (1) agendamento existente preservar×atualizar sem verdade única determinística; (2) AGENTS regra 15 sem o critério mtime+espera da trava sem dono do método/OUTBOX; (3) comando literal sem quoting/escape para espaço, aspas, $, ; e quebra de linha em caminho e em `--proprio`; (4) mensagens de saída e log do script em português fora da lista de exceções técnicas; (5) token no caminho (path) da URL sem rejeição nem máscara, podendo baixar/gravar/logar; (6) autorreferência por symlink sem realpath em destinos, arquivo monitorado e log; (7) evidência EN sem a amarração de hash idêntica à linha PT da 12ª correção. Menores: AGENTS regra 8 com remissão à regra 7 sem condicionar a (c), regra 7 com mensal/roteiro sem condicionar a (h), fuso IANA sem barra rejeitado sem tzdata, `--confirmar-base` sem pendente sem retorno fechado, parâmetro repetido sem regra. |
| 2026-12-31 | commit `455449f` (13ª correção estrutural, sobre `96aa753`) | executor + varredura mecânica de guardrails/contradição | Correções aplicadas aos 7 grupos e menores acima: (1) agendamento existente com verdade única campo a campo (correção expressa atualiza só o campo corrigido depois do backup; silêncio preserva o campo existente como governante registrado e propagado; sem duplicar) em README PT/EN, método e guia; (2) AGENTS regra 15 com o critério mtime+espera da trava sem dono idêntico ao método/OUTBOX; (3) comando literal com quoting de aspas simples (espaço, aspas, $, ; e quebra de linha literais em caminho e `--proprio`, testado em shell POSIX, rodada abaixo); (4) saída e log do script só com tokens neutros (reason=/item=/detail=/tz=/mode=/exit=/output=), sem português fora da lista de exceções; (5) token no caminho (path) da URL rejeitado e mascarado sem baixar, gravar ou logar o valor; (6) autorreferência por symlink via realpath em destinos, arquivo monitorado e log como FALHA; (7) amarração de hash da 12ª idêntica em PT/EN. Menores: AGENTS regra 8 remissão condicionada a (c), regra 7 mensal/roteiro condicionados a (h), fuso IANA sem barra válido sem tzdata, `--confirmar-base` sem pendente com retorno fechado, parâmetro repetido e chave JSON duplicada como FALHA. **Amarração da versão atual:** o commit de correção é `455449fe2baac1eccb6105e543c3151162661fce`, filho direto de `09cdb8b` (HEAD só-evidência da 12ª) na `main`; esta linha com o hash exato foi registrada pelo commit só-evidência seguinte, tocando somente `docs/evidencias.md` — a versão a retestar é `455449f`, não o HEAD só-evidência. **Reteste de agente frio independente pendente** — o executor não retestou a própria correção. |
| 2026-12-31 | commit `455449f` (13ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **12 grupos de gafe** — aprovação parcial de qualquer subconjunto A/B sem mapa determinístico, agendamento existente de mecanismo rejeitado sem destino do auditor, symlink na instalação/escrita/backup com FIFO/enorme e gravar_atomico quebrando symlink, hardlink/caixa, log corrompendo superficies/config/monitorado, outbox EXECUTANDO sem trava sem timeout/recuperação e heartbeat sem formato/fuso e nome de recuperação sem sanitização/colisão, propagação A10/tom/papel/estilo frase a frase no corpo AGENTS/IDENTITY, vazamento de rejeitado em SOUL 14 e AGENTS 12/5/14 com títulos/remissões/numeração/destinos sem estado, guia sem lista final de placeholders de exceções/pastas, lista de idioma sem .corrompido/unico e português gerado, escape de tabelas do índice e comando com crase/quebra, quoting --proprio com valor --algo contra o parser, FAQ de automação agendada sem condição B17/fuso/plataforma. |
| 2026-12-31 | 14ª correção estrutural, sobre `455449f` | executor + varredura mecânica adversarial de bordas | Correções aplicadas aos 12 grupos e menores por enumeração de bordas, não pontual: mapa determinístico de aprovação parcial para qualquer subconjunto A/B item a item, agendamento existente de mecanismo rejeitado/não aprovado desativado/removido com conferência do auditor na lista, escrita/backup com symlink/hardlink/caixa/FIFO/enorme e gravação sem quebrar symlink/hardlink no script, log nunca corrompendo superficies/config/monitorado/base/pendente/trava/script por qualquer apelido, outbox EXECUTANDO sem trava com heartbeat/prazo em formato fechado com fuso e nome de recuperação sanitizado e único, propagação frase a frase de A10/tom/papel/estilo, vazamento de rejeitado removido com título/numeração/remissões/destinos sem estado, lista final fechada de placeholders no guia, lista de idioma com .corrompido/unico/atual/removidos e todo português gerado, escape de Markdown em tabelas e comando com crase/quebra, parser aceitando --proprio '--algo' na forma mandada, FAQ de automação condicionada a B17/fuso/plataforma; menores: campos fechados da ficha/CONFIG de automação, fragmento PT fora da lista EN/evidências, heartbeat de coleta longa, FIFO com FALHA sem pendurar, proxy do urllib desligado, token de segmento opaco como limite declarado. Varredura mecânica de guardrails/contradição: 0 erros (15 arquivos de texto). **Amarração da versão atual:** o commit de correção é `c6073152530f8f368c490bb5f7cd34e0851fe1a6`, filho direto de `581bc5e` (HEAD só-evidência da 13ª) na `main`; esta linha com o hash exato foi registrada pelo commit só-evidência seguinte, tocando somente `docs/evidencias.md` — a versão a retestar é `c607315`, não o HEAD só-evidência. **Reteste de agente frio independente pendente** — o executor não retestou a própria correção. |
| 2026-12-31 | commit `c607315` (14ª correção estrutural) | auditor separado + agente frio independente | **Reprovou nos dois:** 2 comandos ✅, bloco agrupado ✅, zero gafe grave ❌ — auditor reproduziu log corrompendo monitorado com superficies ilegível/inválido (JSON quebrado, FIFO, enorme, "arquivos" não-lista) por enumeração de protegidos que falhava em silêncio, mais ressalvas de mapa parcial, IDENTITY, listas e quoting; frio achou 10 grupos (placeholders fora da lista do guia, leitura prévia sem proteção, config incompleta divergente, base apontando para o script, homônimo × rejeitado, dado com chaves duplas, escape de célula, campos de automação divergentes, FAQ incondicional, subconjuntos extremos/gramática da resposta) e menores. |
| 2026-12-31 | commit `7c7518e56abe21d83c5eec7e70b6e176fb9fba4d` (15ª correção estrutural, filho direto de `4570bec`; versão a retestar é este hash, não o HEAD só-evidência) | executor + testes locais do script + varredura mecânica adversarial | Correções aplicadas por enumeração de bordas e composição: enumeração de protegidos fail-closed (superficies ilegível nas 4 variantes = nenhuma linha de log, FALHA na saída), todo destino × todo destino inclusive o script, config incompleta = FALHA mesmo com parâmetros, gramática fechada da resposta e destino de "nenhum item aprovado", mapa A1 corpo a corpo e fechos A3/A5, A7/B16, A4/B2, leitura prévia protegida, homônimo nunca desativado, dado citado escapado, escape de célula idêntico, campos de automação idênticos nos cinco lugares, FAQ/limites condicionados ramo a ramo PT/EN. Sem reteste frio nesta rodada — auditor separado e agente frio novo vêm depois. |
| 2026-12-31 | commit `7c7518e56abe21d83c5eec7e70b6e176fb9fba4d` (15ª correção) | auditor separado + agente frio independente | **Reprovou nos dois:** 2 comandos ✅, bloco agrupado ✅, zero gafe grave ❌ — parâmetro de destino repetido ou chave duplicada na config escapava da enumeração de protegidos do log (só a primeira ocorrência era enumerada) e o log da falha corrompia o protegido da segunda ocorrência; placeholders com travessão fora da lista fechada do guia; tabelas aprovadas registradas antes do backup datado; mais menores e ressalvas (placeholder aninhado, --log sem valor caindo para a config, rótulo tz= com delimitador cru, falha ao gravar pendente engolida, destino relativo do B16 sem base fechada, HTML/crase fora de tabela/comando, "nenhuma declarada" incondicional residual, forma curta do escape de célula, resíduos de gênero/tom no IDENTITY). |
| 2026-12-31 | commit `6f44fe34618d041d46f307c1142e0db80bcced84` (16ª correção estrutural, filho direto de `ca0db32`; versão a retestar é este hash, não o HEAD só-evidência) | executor + testes locais do script + varredura mecânica adversarial | Correções aplicadas por enumeração de bordas e composição: ambiguidade de invocação fail-closed do log (parâmetro repetido qualquer, chave duplicada qualquer na config, argumento desconhecido, valor ausente = nenhuma linha escrita, FALHA reason=log_protected_unenumerable junto da falha original), gramática de placeholder com qualquer separador e lista fechada igual aos templates 66 = 66 nos dois sentidos, sem placeholder aninhado, backup datado conferido antes de qualquer escrita inclusive tabelas aprovadas, --log sem valor sem cair para a config, rótulo tz= escapado, falha ao gravar pendente com evidência, destino relativo do B16 com resolução fechada, HTML/crase em corpo/título governante escapados, "nenhuma declarada/adicional" condicionadas, escape de célula sem forma curta e com barra invertida como \\, IDENTITY com gênero neutralizado e tom condicionado frase a frase. Sem reteste frio nesta rodada — auditor separado e agente frio novo vêm depois. |
| 2026-12-31 | commit `6f44fe34618d041d46f307c1142e0db80bcced84` (16ª correção) | auditor separado + agente frio independente | **Auditor aprovou com ressalvas; frio reprovou:** 2 comandos ✅, bloco agrupado ✅, zero gafe grave ❌ — **3 graves + 6 menores**: enumeração dos casos sem linha de log divergente ("três casos" no AGENTS/método × cinco na docstring do script, com protegidos não enumeráveis/ambiguidade fora da conta); menção explicativa com literal de chaves duplas nas bordas copiadas para metodo/ contra o zero literal instalado sem exceção; IDENTITY afirmando "comunicação no tom aprovado (A3/B2)" fora dos colchetes com A3 não aprovado e B2 em branco, e atribuição de comunicação objetiva/precisa divergente entre mapa (tom) e corpo (traços). Menores e ressalvas do auditor registrados na rodada da 17ª abaixo. |
| 2026-12-31 | commit `66b86d7dbf5da05c6e15c84308784f11bbc2f9f5` (17ª correção estrutural, filho direto de `b5a1ea2`; versão a retestar é este hash, não o HEAD só-evidência) | executor + testes locais do script + varredura mecânica PT+EN | Correções aplicadas por composição, com enumeração/contagem idêntica em todo lugar que a cita e varredura cobrindo PT e EN igualmente: enumeração única e completa dos cinco casos sem linha de log (sem destino extraível; --log sem valor; sem permissão/não regular; destino protegido; protegidos não enumeráveis — superficies ilegível ou ambiguidade de invocação) idêntica em AGENTS, método, docstring do script e bordas PT/EN; zero literal de chaves duplas explicativo — menção só em notação ‹...› em bordas, docs copiáveis e READMEs, varredura provando zero fora de placeholder real; IDENTITY com a frase do tom condicionada frase a frase (sai inteira sem tom aprovado, sem resíduo) e atribuição única de comunicação objetiva (traço direto)/precisa (traço analítico) no mapa e no corpo; método sem "config completa e/ou parâmetros"; parentética das exceções com instrução expressa de sair inteira na instalação ao rejeitar/corrigir; script validando o destino do log contra os protegidos antes de qualquer efeito (trava/pendente/base), comparação por caixa também em Linux com pasta sem distinção de caixa (sondagem somente leitura, destino inexistente incluído), chave duplicada qualificada igual em todo lugar (config/superficies sem linha de log; base/pendente com linha normal e arquivos intactos), mode= derivado do parser (valor de --proprio nunca vira modo); EN com "no additional exception" condicionado igual ao PT, frase quebrada corrigida, escape do índice com a forma da barra invertida igual aos demais, docstring sem frase órfã. Sem reteste frio nesta rodada — auditor separado e agente frio novo vêm depois. |
| 2026-12-31 | commit `9b04d1cab8a8d63134f79e92bb8461b7cb2b81e3` (18ª correção estrutural, filho direto de `ed2fc86`; versão a retestar é este hash, não o HEAD só-evidência) | executor + testes locais do script + varredura mecânica PT+EN de renderização/enumerações | Correções aplicadas por composição aos 5 graves + 6 menores + ressalvas do auditor da 17ª (auditor aprovou com ressalvas R1/R2; frio reprovou 5 graves + 6 menores, 2 comandos ✅, bloco ✅): (1) caixa Linux fail-closed — sondagem das entradas dentro da pasta, prova de distinção só com entrada com letras cuja caixa trocada não é o mesmo arquivo ou inodes distintos coexistindo; indeterminável (pasta vazia, só dígitos/símbolos, mount que não distingue caixa, raiz sem prova) diferir só na caixa é o mesmo destino, destino inexistente incluído; (2) instalação manual com backup datado conferido como passo 1 antes de baixar/substituir qualquer arquivo nos READMEs PT/EN e no guia; (3) tabela manual EN com as 8 linhas de 4ª célula fundidas na 3ª e varredura de células × cabeçalho e de `<...>` fora de code span em todos os READMEs/docs (renderização); (4) tabela fechada do destino da automação idêntica no passo 4, passo 6, bordas e FAQ PT/EN, ramo a ramo para todo subconjunto de A1/A7/A11/B17 e mecanismos (a)/(c) — sem A1, sem (a) ou sem destino fixado, registro reduzido único CONFIG+MEMORY; (5) exceção nomeada dos comentários e docstrings internas em português do script copiado verbatim na lista técnica única (não traduzir código monitorado por hash), declarada nos limites PT/EN; R2: causas do caso 5 com destino de base/superficies/raiz não extraível em toda enumeração idêntica e lista técnica deduplicada (111 tokens, 111 distintos, idêntica nas 18 ocorrências no total: 17 com tokens entre crases mais a docstring do script sem crases; glosa do token 88 `file:` traduzível, fora dos tokens); menores: B8 na restrição sinônima expressa, retomada por versão mudando fora da promessa de 2 comandos, INDICE rotina diária por modo/fase e condicionada à rejeição, `<item>`/`<valor>`/`<código>`/`<arquivo>` em code span, parentética da frase de parada saindo inteira na instalação, seção nomeada "Estilo de texto em nome da pessoa" no template AGENTS, `/auth/<valor>` rejeitado e mascarado (auth nome forte) e corrida do outbox fechada com reserva atômica por criação exclusiva. Testes do executor registrados abaixo; varredura mecânica nova 0 erros. **Sem reteste frio do executor e sem pronto final: auditor separado e agente frio novo vêm depois.** |
| 2026-12-31 | commit `9b04d1cab8a8d63134f79e92bb8461b7cb2b81e3` (18ª correção) | auditor separado + agente frio independente | **Reprovou nos dois:** 2 comandos ✅, bloco agrupado ✅, zero gafe grave ❌ — auditor: 1 grave estreito (falsa prova de distinção de caixa: entrada straße/ligatura/İ/ı/K ou symlink quebrado como única entrada provava distinção sem distinguir A/a em mount casefold, log A.md sobre protegido a.md) + menores; frio: 5 graves (corrida de recuperação do outbox sem exclusão durante a transição, B16/B18 em branco sem A6/A2 contraditório, ordem de construção da base provisória impossível, tokens EN traduzidos, hardlink monitorado para dono.txt escapando da autorreferência) + 4 menores. |
| 2026-12-31 | commit `b830ab5c59f01250573f569b4c58a3cbe2e339df` (19ª correção estrutural, filho direto de `ac53226`; versão a retestar é este hash, não o HEAD só-evidência) | executor + testes locais do script + varredura mecânica PT+EN de renderização/enumerações/tokens | Correções aplicadas por composição ao grave+menores do auditor e aos 5 graves + 4 menores do frio: prova de caixa estreita (só involução ASCII mesmo comprimento/casefold, lstat dev+inode sem seguir symlink; straße/ligatura/İ/ı/K não provam; symlink quebrado só prova com lstat da grafia trocada ausente/distinto em sistema que distingue, e simulado casefold, mesmo lstat, não prova — resumo alinhado ao teste enumerado), `_dentro` pela prova da pasta pai do componente que difere, hardlink/symlink/caixa de monitorado contra todo derivado (pendente/base/log/trava/dono.txt) por identidade, `/oauth/<valor>` rejeitado/mascarado e `Authorization: Bearer <valor>` mascarado no valor, outbox com exclusão durante toda a recuperação (reserva + trava nova adquirida antes de transicionar, executor normal espera a reserva, versão relida imediatamente antes da escrita, segundo recuperador nunca renomeia trava viva/reserva alheia) idêntico em OUTBOX/AGENTS/método/guia/README/INDICE, B16/B18 em branco sem A6/A2 pendente em todo lugar PT/EN (bordas governam; nenhuma só com A6/A2 aprovado em branco), ordem canônica de construção alcançável (evidências/roteiro/fichas/script+config antes de superficies/teste, cobertura provisória declarada não-exata com automação e exata final antes da base final, sequência NOVIDADE→BASE_CONFIRMADA→SEM_NOVIDADE em todo ramo com (c)), tokens EN neutros restaurados (FALHA, `tz=`), resumos da automação com ramo (iii) sem (c), lista técnica 111/111 em 18 ocorrências com glosa do token 88 traduzível fora dos tokens, slug com pasta `automacoes/<slug>` pré-existente como colisão explícita na tabela, canal do relatório sem A8 nomeando o chat da instalação, manual PT autossuficiente com tabela de placeholders como a EN, promessa de exatamente 2 comandos de calibração harmonizada com limites da plataforma e `mode=invalid` para modos exclusivos. Testes do executor registrados abaixo; varredura mecânica nova 0 erros. **Sem reteste frio do executor e sem pronto final: auditor separado e agente frio novo vêm depois.** |
| 2026-12-31 | commit `b830ab5c59f01250573f569b4c58a3cbe2e339df` (19ª correção) | auditor separado + agente frio independente | **Reprovou nos dois:** 2 comandos ✅, bloco agrupado ✅, zero gafe grave ❌ — auditor: 2 graves + menores (reserva de recuperação órfã sem dono/heartbeat/prazo nem limpeza, deadlock; credencial oauth2/JWT aninhado/Authorization de outro esquema escapando); frio: 11 graves + 15 menores (ordem passo 3 × canônica e rótulos 4a–4i colidindo com mecanismos (a)–(i), slug de automação só símbolos vazio, A2 não aprovado × remoção automática de agendamento, credencial família inteira, Unicode NFC/NFD, reserva/posse/dono/transição do outbox, célula Markdown literal, menores de log/IDENTITY/mode-reason/restore/resposta ambígua). |
| 2026-12-31 | commit `2b9badb378a2b31937f41408e8dbd213923bfa73` (20ª correção estrutural, filho direto de `8e5a647`; versão a retestar é este hash, não o HEAD só-evidência) | executor + testes locais do script + varredura mecânica PT+EN de renderização/enumerações/tokens | Correções aplicadas por composição aos 2 graves + menores do auditor e aos 11 graves + 15 menores do frio: outbox sem deadlock de reserva órfã (reserva com dono/heartbeat/prazo/token, limpeza da própria reserva vazia ao falhar, recuperação de reserva abandonada pelo segundo recuperador sob a mesma exclusão com limpeza de evidência nomeada, posse da trava por token único conferido ao renovar/soltar, dono.txt formato fechado de seis linhas com escape de executor/chave/versão, transição preservando symlink pelo alvo e hardlink no mesmo inode, frase do passo 1 desambiguada, heartbeat só na sua linha, nome de recuperação com corte/hífen/sufixo fechados) idêntico em OUTBOX/AGENTS regra 15/método/guia/README/INDICE + EN; script credencial família inteira (oauth2 segmento forte, JWT aninhado em valor de query/fragmento de qualquer chave rejeitado sem baixar e mascarado, Authorization de qualquer esquema mascarado no valor inclusive entre aspas, nome percent-codificado decodificado antes de conferir, senha= e equivalentes); Unicode NFC/NFD fail-closed em contenção/mesmo destino/log/monitorado/destino corrigido; ordem literal única passo 3 × canônica alcançável em instalação nova e existente, rótulos renomeados 4.1–4.9 sem colidir com mecanismos (a)–(i), sem (c) qualificado por (a)+destino com ramo (ii); slug de automação só símbolos/emoji com fallback `automacao-<posição>` em todo destino; remoção de agendamento nunca automática, só decisão expressa no caso ou pendência nomeada, idêntico nas bordas; célula escapando crase/link/imagem/ênfase de dado literal em todo lugar e B7 EN com `<deadline>` em crase igual ao PT; templates exigindo A6 e B16 os dois explícitos para "nenhuma declarada"; resumo de symlink quebrado alinhado ao teste; menores: log com abertura segura por fd/identidade e linha única sem intercalar, rename preservando dono/xattr quando possível com ACL declarada, IDENTITY com traços em substantivos neutros, valores mode=/reason= e token= como exceção técnica declarada fora da contagem, resíduo PT do manual EN traduzido, restore só do próprio com rótulo own_not_absorbed, resposta ambígua exatamente nada aprovado harmonizada. Testes do executor: 71 testes locais enumerados na rodada da 20ª abaixo, varredura mecânica PT+EN nova. Sem reteste frio do executor e sem pronto final: auditor separado e agente frio novo vêm depois. |
| 2026-12-31 | commit `209aa668ed3304e08d81ab7a3fd3610dbcf59312` (21ª correção estrutural, filho direto de `f1f4f30`; versão a retestar é este hash, não o HEAD só-evidência) | executor + testes locais na forma real + varredura mecânica PT+EN | Correções aplicadas por composição aos graves do auditor e do frio sobre a 20ª: Authorization de qualquer esquema (Digest/Hawk/AWS4/Basic/Token/Bearer, parâmetros nome=valor) mascarado na linha inteira, cabeçalho de credencial (Proxy-Authorization/Cookie/Set-Cookie/X-Api-Key/WWW-Authenticate) idem e password:/senha: frase inteira até o fim da linha; dono.txt da trava e da reserva em formato único de sete linhas com prazo= (lista reserva idêntica em OUTBOX/AGENTS/método/guia/README/INDICE e EN); crash de reserva+trava nova órfãs com ordem composta escrita (trava vigente para trava/, reserva abandonada para reserva-anterior/, só então trava nova), reserva aninhada do terceiro recuperador com caminho nomeado reserva-anterior/reserva-anterior/trava/, isenção escrita do dono da reserva, bloco fechado de registro de aprovação no manual PT/EN/guia e zero literal de chaves duplas em documento copiável/instalado; log com identidade do fd conferida contra todos os protegidos antes de escrever (hardlink plantado na corrida e alvo de symlink pendurado sem linha no protegido); toda abertura de caminho conferido com O_NONBLOCK + fstat do fd (JSON, assinatura, posse/renovação do dono, log, gravação atômica), não-regular nunca bloqueia; dono inicial por criação exclusiva O_EXCL\|O_NOFOLLOW com hardlink plantado nunca truncado, remoção da própria trava na ordem escrita por identidade e token só depois de o dono existir; gravação atômica com alvo de symlink conferido contra destinos aprovados/protegidos e contenção na trava. Testes do executor na forma real: 50/50 enumerados na rodada da 21ª abaixo, mais a rodada da 20ª reexecutada 71/71; varredura mecânica PT+EN 0 erros. Sem reteste frio do executor e sem pronto final: auditor separado e agente frio novo vêm depois. |
| 2026-12-31 | commit `209aa668ed3304e08d81ab7a3fd3610dbcf59312` (21ª correção) | auditor separado + agente frio independente | **Reprovou nos dois:** 2 comandos ✅, bloco A1–A11+B1–B18+C ✅, zero gafe grave ❌ — auditor: 3 graves; frio: 7 graves + 8 menores (credencial em forma JSON/aspas/percent/dobrada e WWW-Authenticate/Proxy-Authenticate, contenção do log na trava na corrida do pai symlink, fonte da reserva do outbox sem chave/versão inventadas, manual sem destino alcançável sem (a), backup do só-B, renderização de célula/ângulo/comando, superficies enorme sem limite/prazo total e menores enumerados). |
| 2026-12-31 | commit `70e6a7f08b19ac9bb9f92451bf73167e4e7c529f` (22ª correção estrutural, filho direto de `87f4ab6`; versão a retestar é este hash, não o HEAD só-evidência) | executor + testes locais na forma real + varredura mecânica PT+EN | Correções aplicadas por composição aos 3 graves do auditor e aos 7 graves + 8 menores do frio sobre a 21ª: credencial família inteira em forma literal/percent/aspas/JSON/=/:/dobrado (WWW-Authenticate/Proxy-Authenticate/authenticate linha inteira, password= frase, JSON/aspas, percent Authorization/password, continuação indentada); log com contenção na trava reconferida dentro da escrita, pai fixado por fd sem criar arquivo dentro da trava na corrida do pai symlink; outbox com fonte da reserva sem inventar (chave provisória derivada do token, versao_esperada=0 antes da v1, identificação depois, nenhuma/múltiplas EXECUTANDO, múltiplas reservas abandonadas em ordem escrita, voltou viva reconferido e restaurado em todo ramo); manual numa ordem só (backup → baixar staging → registro → canônica) com destino alcançável sem (a) no ramo reduzido da MEMORY e só-B em dados-aprovados; backup só-B com backup/inventário do arquivo existente; renderização pipe de célula escapado, `automacao-<posição>` em code span, comando do índice em bloco cercado, varredura células/ângulos/comandos; superficies enorme com limite de 10.000 itens, duplicado linear por hash de identidade e prazo total de 900s declarado; menores reason 52=52 com lock_owner_unwritable, durabilidade do log (escrita curta completada + fsync arquivo/pasta), slug posição contando aprovadas e transliteração ß/ø/ł, escape das bordas em code span, heartbeat futuro com saída fechada, config relativa na pasta real, guia B18 sem redundância e esta linha de hash. Testes na forma real 37/37 enumerados na rodada da 22ª; varredura PT+EN 0 erros. Sem reteste frio do executor e sem pronto final: auditor separado e agente frio novo vêm depois. |
| 2026-12-31 | commit `70e6a7f08b19ac9bb9f92451bf73167e4e7c529f` (22ª correção) | auditor separado + agente frio independente | **Reprovou nos dois:** 2 comandos ✅, bloco A1–A11+B1–B18+C ✅, zero gafe grave ❌ — auditor: grupos G1–G4 + menores (credencial em encoding/equivalente, pai do log/gravação em corrida, superficies enorme, manual/índice/evidências); frio: 5 graves + 9 menores. |
| 2026-12-31 | commit `43bb15f3920e37851d60cd1f597177021fc5303d` (23ª correção estrutural, filho direto de `b120f2a`; versão a retestar é este hash, não o HEAD só-evidência) | executor + testes na forma real + varredura PT+EN | Correções aplicadas por composição aos grupos G1–G4 + menores do auditor e aos 5 graves + 9 menores do frio da 22ª: credencial em qualquer encoding/equivalente, pai do log/gravação fixado por identidade, enorme com limite antes de enumerar e prazo desde o início, manual/índice/evidências sem linha órfã, menores enumerados. Testes do executor registrados abaixo; **sem reteste frio pelo executor e sem pronto final: auditor separado e agente frio novo vêm depois.** |
| 2026-12-31 | commit `43bb15f3920e37851d60cd1f597177021fc5303d` (23ª correção) | auditor separado + agente frio independente | **Reprovou nos dois:** 2 comandos ✅, bloco A1–A11+B1–B18+C ✅, zero gafe grave ❌ — auditor: entidade HTML em nome sem aspas em texto/URL e menores (entidade nomeada, escape de separador, XML, valor na linha seguinte, janela pai reconferência→troca/escrita, contenção não-Linux, prazo desde a execução e não do disparo, slug 48 sem hífen, convite nas evidências); frio: 11 graves + 6 menores. |
| 2026-12-31 | commit `1d35d48dd09a0d24e41ca590b67d12404dfeed0d` (24ª correção estrutural, filho direto de `245bb17`; versão a retestar é este hash, não o HEAD só-evidência) | executor + testes na forma real + varredura PT+EN | Correções aplicadas por composição ao auditor e aos 11 graves + 6 menores do frio da 23ª: credencial em entidade/XML/homóglifo/leetspeak/arquivo com chave mascarada, pai/corrida sem criar proibido e janela declarada, outbox com reconferência antes do rename, enorme com scandir limitado e prazo desde o disparo, DST instalado e menores enumerados. Testes do executor registrados abaixo; **sem reteste frio pelo executor e sem pronto final: auditor separado e agente frio novo vêm depois.** |
| 2026-12-31 | commit `1d35d48dd09a0d24e41ca590b67d12404dfeed0d` (24ª correção) | auditor separado + agente frio independente | **Reprovou nos dois:** 2 comandos ✅, bloco A1–A11+B1–B18+C ✅, zero gafe grave ❌ — auditor: homóglifo maiúsculo, XML com namespace, arquivo com ponto na chave e dono da trava por caminho sem `dir_fd`, mais menores; frio: G1 restabelecimento removendo o pendente sem reconferir a trava, G2 prazo de URL no redirecionamento, G3 base final incondicional no método/manual, G4 escape de crase/code span, mais 8 menores. |
| 2026-12-31 | commit `a1333a345b8c911ea27fbd2a96cae2619f846d0c` (25ª correção estrutural, filho direto de `7477bbd`; versão a retestar é este hash, não o HEAD só-evidência) | executor + testes na forma real + varredura PT+EN | Correções aplicadas por composição ao auditor e ao frio da 24ª: credencial com homóglifo maiúsculo/minúsculo normalizado antes da conferência em texto, URL e arquivo, XML com namespace em tag e atributo, arquivo `password.<segredo>`/`secret.<segredo>` com separadores em todo componente do caminho e da URL (`password.txt` sem valor fica) e valor na primeira linha não vazia seguinte com limite explícito; trava com dono criado, renovado e removido só por `dir_fd` fixado na aquisição, nascida como pasta temporária única renomeada sem substituir (identidade divergente falha sem efeito na vítima) e remoção do pendente reconferindo a posse em todo modo, restabelecimento incluído; prazo de URL de 60 segundos e total restante em cada abertura e salto de redirecionamento, com servidor lento no redirecionamento como FALHA de prazo; base final no método, no guia e no manual com o ramo sem escrita monitorada igual ao prompt em todo lugar; renderização com escape de crase na forma correta do CommonMark nas 8 ocorrências, varredura de pareamento de code span e code span parcial do passo 6 corrigido; menores: janela de queda do processo no exchange nomeada, tabela desta página com o hash da versão atual, docstring com reason 51 nomeados + `unexpected_error` enumerando 52, "nenhuma adicional" local exigindo B18 e A2, ordem manual com a ficha antes do índice nomeada, limite do nome inventado sem tzdata, chaves `atual`/`removidos` obrigatórias no pendente e prova de caixa em macOS/Windows igual ao mecanismo. Testes do executor na forma real: 52/52 enumerados abaixo; varredura mecânica PT+EN 0 erros (16 arquivos de texto, convite 1× só no rodapé de cada README e 0 nesta página, bloco A1–A11+B1–B18 nos dois READMEs, reason 52, pareamento de code span, sanitização sem e-mail/CPF, paridade PT/EN dos termos da rodada). Sem reteste frio do executor e sem pronto final: auditor separado e agente frio novo vêm depois. |
| 2026-12-31 | commit `a1333a345b8c911ea27fbd2a96cae2619f846d0c` (25ª correção) | auditor separado + agente frio independente | **Reprovou nos dois:** 2 comandos ✅, bloco A1–A11+B1–B18+C ✅, zero gafe grave ❌ — auditor: credencial em arquivo com extensão antes do segredo, segredo curto como extensão final, separadores fora da lista, espaço em texto solto, e menores (Σ/tabela de homóglifos, XML com dois-pontos, sobremáscara de caminho, docstring sem o ramo da base final); frio: bordas do README (25.930) divergentes das dos docs (25.177, diferença de 753), e menores (cláusula de outbox em AGENTS/método divergente do OUTBOX, escape no EN, nome com mais de 80 caracteres, `--proprio` sem URL, `dir_fd` no Windows). |
| 2026-12-31 | commit `1bbb7ea58ca37047d3d9c7602e5de818df5a09c5` (26ª correção estrutural, filho direto de `6035d83`; versão a retestar é este hash, não o HEAD só-evidência) | executor + testes na forma real + varredura PT+EN | Correções aplicadas por composição ao auditor e ao frio da 25ª: credencial em arquivo por composição invertida — prefixo sensível seguido de qualquer separador não-alfanumérico mascara tudo depois do primeiro separador, preservando só a extensão final conhecida da lista sem valor (`password.txt` fica; extensão antes do segredo, segredo curto como extensão final e extensão desconhecida mascaram), espaço em texto solto vale igual a chave (`password <frase>`, `secret.txt <frase>`), nome sensível com mais de 80 caracteres mascara igual, XML com dois-pontos em qualquer posição da tag/atributo mascara, tabela de homóglifos completa para a família (Σ e demais gregos/cirílicos que imitam letra latina), sobremáscara de caminho/prosa declarada (`password-policy.txt` vira `password-***.txt`, identidade pelo hash) e docstring com o ramo da base final sem escrita monitorada; bordas idênticas byte a byte no README PT, no método, no guia e no como-funciona-junto (27.014 caracteres, hash conferido nos 4) com as cláusulas da 25ª propagadas e o equivalente no EN, cláusula de outbox EXECUTANDO de AGENTS/método idêntica à do OUTBOX, escape do EN na mesma estrutura do PT, `--proprio` restabelecendo item de arquivo e de URL, e limite `dir_fd`/Windows declarado (`dir_fd` é mecanismo POSIX; no Windows o script sai FALHA declarada sem prometer trava nem escrita atômica). Testes do executor na forma real: 79/79 enumerados abaixo, mais a regressão da 25ª 52/52; varredura mecânica PT+EN 0 erros (16 arquivos de texto, convite 1× só no rodapé de cada README e 0 nesta página, bordas PT 4/4 e outbox 3/3 por hash, bloco A1–A11+B1–B18 nos dois READMEs, reason 52, pareamento de code span, sanitização sem e-mail/CPF). Sem reteste frio do executor e sem pronto final: auditor separado e agente frio novo vêm depois. |

## Recorded results

| Date | Version tested | Tester | Result |
|---|---|---|---|
| 2026-12-23 | iteration 1 (pre-fix) | internal simulation | **Failed:** 4 commands from the person (limit: 2) and 13 questions, from two onboardings in sequence and placeholders with no default. |
| 2026-12-23 | iteration 2 (merged onboarding) | simulation by the same agent that fixed it + a separate auditor rechecking counts and re-running the gate script (7/7) | 2 commands, 1 interaction, 8 grouped questions, zero serious flaws **in the simulation**. Limit declared then and kept here: the fixer's own simulation proves the design, it does not replace an independent cold agent. |
| 2026-12-30 | commit `06e10a0` (minimal fix on `8209d7a`) | new independent cold agent | **Failed:** passed the 2 commands and the grouped questions, but found **6 serious flaws** — the complete-system promise was bigger than the procedure after "approved". |
| 2026-12-31 | commit `6a3108b` (1st structural fix) | independent cold agent | **Failed:** 2 commands ✅, grouped questions of 29 items ✅, **3 serious flaws + 1 minor**. |
| 2026-12-31 | commit `96f5a15` (2nd structural fix) | independent cold agent | **Failed:** 2 commands ✅, grouped block of 29 items ✅, **8 serious flaws** + a minor caveat. |
| 2026-12-31 | commit `0f36a40` (3rd structural fix) | independent cold agent | **Failed:** 2 commands ✅, grouped block of 29 items ✅, **15 serious flaws** reading deeper — among them a mechanism/exception with no rejection destination, a partially answered subfield with no default, a fictional example copied into a governing file, baseline order diverging between prompt/guide/method, automation with no complete record, the agent's own record generating false news, a collection executor with no concrete definition, the script exiting with a code other than 0/2 on structurally wrong JSON and accepting credential/private-host URLs, an outbox with no defined atomicity, additions/protected folders diverging between files, a literal contradiction in the English path, no default routine channel, a merge with no governing criterion, and this evidence not yet public. |
| 2026-12-31 | commit `a300bea` (4th structural fix) | independent cold agent | **Failed:** 2 commands ✅, grouped block of 29 items ✅, **14 flaw groups** reading deeper — a duplicated orphan fragment in the index template, mechanism (d) with no rejection map, an unconditional auditor checklist against rejection, missing destinations in rejected branches ((f)/(a)/(h)), MEMORY placeholders with no deterministic destination, partial subfields and slugs with no closed rule, IDENTITY traits outside the derivation table, merge-by-silence against an existing rule with no closed governance, a "verified" executor with no immediately possible test, a new local-file surface with contradictory destinations, an outbox with no canonical normalization or closed version sequence, Portuguese missing from the EN technical-exceptions list, the manual guide order breaking the canonical order, and this evidence not tying the version to the commit nor logging the script tests. |
| 2026-12-31 | commit `27d6ca8` (5th structural fix) | independent cold agent | **Failed:** 2 commands ✅, grouped block of 29 items ✅, **10 flaw groups** — (1) an answered topic with no Detail File slug/pointer (B13/B15/B6/B10/B14); (2) a pending-verification executor with no silent-dispatch log, promotion evidence, wake-up routine removal, or named single current schedule; (3) an orphan outbox lock with no procedure to write INCERTO and remove the lock with executor/version; (4) partial subfields with no closed destination (B7 deadline with no goal, B15 with no account, B8/B9 pending items sub-subfield by sub-subfield, B1 blank name leaving a comma residue in MEMORY); (5) the reserved slug instalacao-musimax and automation×front collision with no deterministic rule; (6) a merge with no single outcome for existing IDENTITY traits/emoji × blank B2 and an inventory/backup/plan missing existing state (musimax-estado, outbox, records, superficies.json, roadmap, same-named schedules); (7) rejecting the auditor (f) with no full map of AGENTS rules 2, 12, 14, and 16, risking silently breaking (b)/(e); (8) correcting in B16 only superficies.json or only the state location with no configurable script or tested executable propagation; (9) an auditor demanding zero double-brace placeholders against the double-brace example notation installed in the docs; (10) script counts 20×19 with no round label and incomplete EN translation. |
| 2026-12-31 | commit `09b0d4e` (6th structural fix) | independent cold agent | **Failed:** 2 commands ✅, grouped block of 29 items ✅, **20 flaw groups** reading deeper — B2 partials with no single outcome, rejected mechanisms leaking into AGENTS/specification/SOUL/record, partial corrections with no closed propagation, unnamed script destinations, corrupted state with no closed merge, silence × existing rule/schedule with no single governing value, protected folder equal to a destination, front/slug/automation limits, token URLs in plain text, script with no error log/timezone/concurrency handling absorbing news before the report, executor with no negative test, inexact monitoring coverage, outbox with no repeat discriminator, physical auditor with no safety lock, incomplete EN, manual with wrong notation, MEMORY duplications, evidence with no raw log, open formats, and platform handling with no pending procedure. |
| 2026-12-31 | commit `2e1651d` (7th structural fix) | independent cold agent | **Failed:** 2 commands ✅, grouped block of 29 items ✅, **11 flaw groups** — (1) contradictory surface coverage across index, how-it-works-together, and README; (2) outbox key serialization diverging across AGENTS, OUTBOX, and method (discriminator missing in AGENTS, contradictory target normalization); (3) rejected mechanisms leaking into the AGENTS header and rules 1/12, SOUL 14.4/14.5, and MEMORY automations, with no deterministic removal map in every template; (4) script accepting secrets in `auth`/`key` and similar query parameters, writable to baseline/pending/log; (5) empty or incomplete config/superficies becoming false silence, a default destination, no log, or a local timezone; (6) baseline with no closed procedure (first run, executor test without an interleaved `--confirmar-base`, silence never reaching the literal SEM_NOVIDADE); (7) B16 correcting only the state location with no rule for nested destinations; (8) step-6 automation without CONFIG/Detail File in the exact superficies coverage; (9) raw evidence log diverging from the script's real output and the version not tied to the failed commit; (10) outbox lock with no who/when for heartbeat renewal and no defined 5–15 window; (11) partial approval with no deterministic A×B dependency procedure. 7th-fix auditor complement: adjacent duplications (specification, how-it-works-together, method), glued sentences (AGENTS, SOUL, script docstring), and a ZIP promising 17 files with social-preview.png against a 16-file public tree without the PNG. |
| 2026-12-31 | commit `53d9ab9` (8th structural fix) | independent cold agent | **Failed:** 2 commands ✅, grouped block of 29 items ✅, **3 flaw groups** — (1) an uninformed timezone with no closed branch across config/script/baseline/step 4.7/step 6.5/auditor, risking invented UTC or a permanent FALHA and mechanism (c) with neither an executable destination nor a coherent pending state everywhere; (2) B-only approval with no closed record destination, without making clear that no A template/mechanism/exception/table is installed and which files are writable; (3) a corrected language on the PT path with no item-by-item technical-exceptions list in the PT prompt and the step-1 files, no single auditor criterion, and the EN demo with an incomplete superficies.json formula. |
| 2026-12-31 | commit `62128a1` (9th structural fix, on `53d9ab9`) | independent cold agent | **Failed:** 2 commands ✅, grouped block of 29 items ✅, **3 flaw groups** — (1) only-A / partial A+B approval with no deterministic governing-file map: an unapproved B item's blank could be applied (additional exception/folder/name invented or declared absent, section deleted) with no named pending section and no auditor pending variant with zero placeholders; (2) a corrected language whose stop phrase had no approvable equivalent within the 2 commands (exact text generated without approval, or an extra question) and, in EN, an unknown response language with no closed A3/A5 branch; (3) the technical list without backticks/code on rendered surfaces (evidence and EN manual), with `<slug>` and similar invisible in GitHub rendering, and no named caveat for absent Python/shell. Fixes that version had applied to the previous 3 groups: a no-governing-timezone branch with config fuso="não informado" literal accepted by the script (executable collection/provisional baseline/final baseline/silence test, no-offset log, never UTC or a permanent FALHA, routines declared pending timezone); a no-A-approved branch whose only writable file is ~/workspace/musimax-dados-aprovados.md, with no template/mechanism/exception/table/merge installed; a single item-by-item technical-exceptions list in the PT and EN prompts, in the step-1 files, and in the auditor's single criterion, and PT/EN demos with the complete superficies.json formula. Kept: 2 commands, the 29-item block, the viral format, sanitization, no spending, no history rewrite, a ZIP with 16 text files and no social-preview.png, and the single footer invite in each README. **Version tied to the commit:** the exact hash is the `main` HEAD containing this page, read in the repository, the direct child of the failed commit `53d9ab9`; a later evidence-only commit updating only this page does not change the tested version, which remains the immediately preceding commit, cited by hash in the retest record — verifiable in the public history. **Independent cold-agent retest pending** — no result is claimed before it, and the executor did no retest. |
| 2026-12-31 | commit `861c6d2` (10th structural fix, on `62128a1`) | executor + mechanical rendering/duplication/contradiction sweep | Fixes applied to the 3 groups above: deterministic only-A / partial A+B map in the governing files (approved-and-blank B item uses its blank destination; unapproved B item never uses a blank or presumed value and stands as a named pending section per item, with no invented additional exception/folder/name and no deleted section; auditor pending variant with zero placeholders inside pending sections too); corrected language with an approvable stop-phrase rule inside the 2 commands (the person's exact phrase, the literal equivalent approved by the A3 rule, or the named pending section when there is no unambiguous equivalent; no exact text without approval and no extra question) and EN closed branch for unknown response language (the prompt's English and `STOP EVERYTHING` govern without an explicit correction); single technical list in backticks/code item by item on every surface (prompt, step-1 files, evidence, PT/EN manual, and auditor criterion, identical list), `<slug>` and similar visible when rendered, and the named no-Python/shell branch (script/config installed, collection/baseline/silence neither executed nor claimed, pending item named, auditor not failing the install for the missing execution). **Independent cold-agent retest pending** — the executor did not retest its own fix. **Failed the cold retest:** 2 commands ✅, grouped block of 29 items ✅, **3 flaw groups** — (1) the exact parametric command missing `--fuso` in A7/A8/step 5/B16/6.5/manual of the PT/EN READMEs (four destinations enumerated where the script requires five); (2) the operational method saying to create a `rotina-*.md` instruction with no timezone informed and, in the next sentence, not to create one with no governing timezone; (3) this page with no citable tie to the current version (the 10th-fix row with no hash and no verifiable evidence-only commit procedure). Minors: a truncated sentence in how-it-works-together, the EN manual B15 row incomplete for blank accounts with another subfield answered, EN A1 missing the PT collision sentence for exceptions/folders, and the script neither declaring the DNS-rebinding limit in the host check nor clearing the old pending file on a successful re-establishment. |
| 2026-12-31 | commit `37ced41` (11th structural fix, on `861c6d2`) | executor + mechanical parameter-enumeration/contradiction sweep | Fixes applied to the 3 groups and minors above: the exact parametric command with the five destinations in every enumeration (--superficies, --base, --raiz-estado, --log, --fuso, or --config with the five keys superficies/base/raiz_estado/log/fuso) across the PT/EN READMEs (A7/A8/step 5/B16/6.5/manual), docs, and templates, the literal command tested by executing it (11th-fix round below); a single truth for `rotina-*.md` with no governing timezone, the same as prompt step 5 (none created in that install, not even if scheduling support is also missing; the instruction is born only with a governing timezone and no scheduling support) in the method, the guide, and how-it-works-together; the truncated sentence restored, the EN manual B15 row with the complete destination for blank accounts with another subfield answered, EN A1 with the approved-exception/protected-folder collision sentence the same as PT, the script declaring the DNS-rebinding limit (validation resolves and the connection resolves again; no guarantee against zero-TTL rebinding) and a successful re-establishment deleting the old pending file. **Current-version tie, citable with no wrong hash:** the fix commit is `37ced416e147e9379d4f81b4c271a3e5a505affc`, the direct child of the failed `861c6d2` on `main`; this row with the exact hash was recorded by the following evidence-only commit, which touched **only** `docs/evidencias.md` — a commit does not contain its own hash, so the cited hash is the fix commit's, read from the history and never presumed. **Verifiable evidence-only procedure:** the evidence-only commit changes no tested material — the check is its diff, one file only — and the version to retest is the cited hash, not the evidence-only HEAD. After the retest, the result is recorded citing that same hash by the same procedure. If a commit touches any other file, it is not evidence-only: it is a new version, with its own row. **Current-version tie:** the fix commit is `96aa753215ee7647fe4d7f14aa24603035f9c44f`, the direct child of `d483217` (the 11th fix's evidence-only HEAD) on `main`; this row with the exact hash was recorded by the following evidence-only commit, touching only `docs/evidencias.md` — the version to retest is `96aa753`, not the evidence-only HEAD. **Independent cold-agent retest pending** — the executor did not retest its own fix. |
| 2026-12-31 | commit `37ced41` (11th structural fix) | independent cold agent | **Failed:** 2 commands ✅, grouped block of 29 items ✅, **9 flaw groups** — (1) the guide writing the double-brace placeholder format as an example against the literal installed zero, with no deterministic substitution checked by count; (2) only-A with B2/B7/B8 unapproved and no closed destination for the IDENTITY/SOUL placeholders, risking a blank destination being applied; (3) the no-Python/shell branch promising news with no baseline and unconditioned on rejected (c)/(a) and on existing pending-item destinations; (4) an existing same-name schedule with a different definition and no update-vs-preserve outcome, an old command able to monitor an old destination against the approved governing value; (5) rejecting an exception without removing/declaring synonymous restrictions in B5/B15/B17/A5, with no precedence between express rejection and silence; (6) the script with no distinct base-derived destinations (pending/lock), no bar on a self-referential monitored file, and ZoneInfo without tzdata becoming a permanent FALHA for a valid timezone; (7) the PT/EN demo with incomplete destinations (backup/inventory, estado-coleta, log, automations Detail File); (8) the manual/guide table with B5–B7, B11–B13, and B15 subfields (blank account with another subfield answered) diverging from the prompt; (9) an orphan lock with no owner/heartbeat and no mtime/wait recovery criterion that never steals a live lock. |
| 2026-12-31 | commit `96aa753` (12th structural fix, on `37ced41`) | executor + mechanical guardrail/contradiction sweep | Fixes applied to the 9 groups above: (1) example notation only as `‹LIKE_THIS›` with no double braces in the guide and PT/EN READMEs, and deterministic placeholder substitution with a recorded zero-count sweep (governing value, named pending section, or line/section deleted by the closed destination); (2) only-A with B2/B7/B8 unapproved giving every IDENTITY/SOUL placeholder a closed destination as a named pending section, with no blank destination applied; (3) the no-Python/shell branch conditioned on (c) in force (requiring (a)), news without a baseline never promised (declared initial manual reference), and pending items only in existing destinations; (4) an existing same-name schedule updated in place to the executable approved governing value, with no old command monitoring an old destination and no duplication, or an exact pending item declared; (5) a rejected exception removing synonymous default/silence restrictions in B5/B15/B17/A5 and the person's express restriction declared as a scoped rule, with express-rejection-vs-silence precedence; (6) the script with distinct base-derived destinations, self-referential monitored file and self-referential log as code-2 FALHA, and a valid IANA timezone without tzdata in the named no-tzdata branch with no permanent FALHA (12th round below, 14 local runs, codes 0/2 only); (7) the PT/EN demo with complete destinations (backup/inventory, the 4 metodo/ docs, estado-coleta, log, projects and automations Detail Files); (8) the guide table and the EN manual table with B5, B6, B7, B11, B12, B13, and B15 blank-account subfields the same as the prompt; (9) an orphan lock with no owner/heartbeat under an mtime+wait criterion and recovery that never steals a live lock, in the outbox, the method, and the auditor. **Current-version binding:** the fix commit is `96aa753215ee7647fe4d7f14aa24603035f9c44f`, direct child of `d483217` (the 11th evidence-only HEAD) on `main`; this line with the exact hash was recorded by the following evidence-only commit, touching only `docs/evidencias.md` — the version to retest is `96aa753`, not the evidence-only HEAD. **Independent cold-agent retest pending** — the executor did not retest its own fix. |
| 2026-12-31 | commit `96aa753` (12th structural fix) | independent cold agent | **Failed:** 2 commands ✅, grouped block of 29 items ✅, **7 flaw groups** — (1) existing schedule preserve×update with no single deterministic truth; (2) AGENTS rule 15 without the method/OUTBOX mtime+wait criterion for an ownerless lock; (3) literal command with no quoting/escaping for space, quotes, $, ;, and line breaks in paths and in `--proprio`; (4) script output and log messages in Portuguese outside the technical-exception list; (5) token in the URL path with no rejection or masking, able to be fetched/written/logged; (6) symlink self-reference with no realpath across destinations, monitored file, and log; (7) EN evidence without the hash binding identical to the PT 12th-fix line. Minors: AGENTS rule 8 referencing rule 7 unconditioned on (c), rule 7 monthly/roadmap unconditioned on (h), slashless IANA timezone rejected without tzdata, `--confirmar-base` with no pending file and no closed return, repeated parameter with no rule. |
| 2026-12-31 | commit `455449f` (13th structural fix, on `96aa753`) | executor + mechanical guardrail/contradiction sweep | Fixes applied to the 7 groups and minors above: (1) existing schedule under a single field-by-field truth (an express correction updates only the corrected field after the backup; silence preserves the existing field as the recorded, propagated governing value; no duplication) across the PT/EN READMEs, method, and guide; (2) AGENTS rule 15 with the ownerless-lock mtime+wait criterion identical to the method/OUTBOX; (3) literal command with single-quote quoting (space, quotes, $, ;, and line breaks literal in paths and `--proprio`, tested in a POSIX shell, round below); (4) script output and log with neutral tokens only (reason=/item=/detail=/tz=/mode=/exit=/output=), no Portuguese outside the exception list; (5) token in the URL path rejected and masked without fetching, writing, or logging the value; (6) symlink self-reference via realpath across destinations, monitored file, and log as FALHA; (7) 12th-fix hash binding identical in PT/EN. Minors: AGENTS rule 8 reference conditioned on (c), rule 7 monthly/roadmap conditioned on (h), slashless IANA timezone valid without tzdata, `--confirmar-base` with no pending file under a closed return, repeated parameter and duplicate JSON key as FALHA. **Current-version binding:** the fix commit is `455449fe2baac1eccb6105e543c3151162661fce`, direct child of `09cdb8b` (the 12th evidence-only HEAD) on `main`; this line with the exact hash was recorded by the following evidence-only commit, touching only `docs/evidencias.md` — the version to retest is `455449f`, not the evidence-only HEAD. **Independent cold-agent retest pending** — the executor did not retest its own fix. |
| 2026-12-31 | commit `455449f` (13th structural fix) | independent cold agent | **Failed:** 2 commands ✅, grouped block of 29 items ✅, **12 flaw groups** — partial approval of any A/B subset with no deterministic map, an existing schedule for a rejected mechanism with no auditor destination, symlink in install/writing/backup with FIFO/huge files and atomic writing breaking symlinks, hardlink/case, the log corrupting surfaces/config/monitored files, outbox EXECUTANDO with no lock and no timeout/recovery and heartbeat with no format/timezone and a recovery name with no sanitization/collision rule, sentence-by-sentence A10/tone/role/style propagation in the AGENTS/IDENTITY body, rejected-mechanism leakage in SOUL 14 and AGENTS 12/5/14 with titles/cross-references/numbering/stateless destinations, the guide with no final placeholder list for exceptions/folders, the language list missing .corrompido/unico and generated Portuguese, index table escaping and a command with backtick/line break, quoting --proprio with a --algo value against the parser, the scheduled-automation FAQ with no B17/timezone/platform condition. |
| 2026-12-31 | 14th structural fix, on `455449f` | executor + adversarial mechanical edge sweep | Fixes applied to the 12 groups and minors by edge enumeration, not point patches: deterministic partial-approval map for any A/B subset item by item, an existing schedule for a rejected/non-approved mechanism disabled/removed with the auditor checking the list, writing/backup under symlink/hardlink/case/FIFO/huge rules and script writing that breaks neither symlink nor hardlink, the log never corrupting surfaces/config/monitored files/baseline/pending/lock/script under any alias, outbox EXECUTANDO with no lock under a closed heartbeat/deadline format with timezone and a sanitized unique recovery name, sentence-by-sentence A10/tone/role/style propagation, rejected leakage removed with title/numbering/cross-references/stateless destinations, the guide's closed final placeholder list, the language list with .corrompido/unico/atual/removidos and all generated Portuguese, Markdown escaping in tables and a command with backtick/line break, the parser accepting --proprio '--algo' in the mandated form, the automation FAQ conditioned on B17/timezone/platform; minors: closed automation record/CONFIG fields, no PT fragment in the EN/evidence list, long-collection heartbeat, FIFO as FALHA without hanging, urllib proxy disabled, opaque-segment token as a declared limit. Mechanical guardrail/contradiction sweep: 0 errors (15 text files). **Current-version binding:** the fix commit is `c6073152530f8f368c490bb5f7cd34e0851fe1a6`, direct child of `581bc5e` (the 13th evidence-only HEAD) on `main`; this line with the exact hash was recorded by the following evidence-only commit, touching only `docs/evidencias.md` — the version to retest is `c607315`, not the evidence-only HEAD. **Independent cold-agent retest pending** — the executor did not retest its own fix. |
| 2026-12-31 | commit `c607315` (14th structural fix) | separate auditor + independent cold agent | **Failed both:** 2 commands ✅, grouped block ✅, zero serious flaws ❌ — the auditor reproduced the log corrupting a monitored file with unreadable/invalid superficies (broken JSON, FIFO, oversized, "arquivos" not a list) through a protected-items enumeration that failed silently, plus caveats on the partial map, IDENTITY, lists, and quoting; the cold agent found 10 groups (placeholders outside the guide list, unprotected prior reading, divergent incomplete config, baseline pointing at the script, same-name schedule × rejected, data with double braces, cell escaping, divergent automation fields, unconditional FAQ, extreme subsets/answer grammar) and minors. |
| 2026-12-31 | commit `7c7518e56abe21d83c5eec7e70b6e176fb9fba4d` (15th structural fix, direct child of `4570bec`; the version to retest is this hash, not the evidence-only HEAD) | executor + local script tests + adversarial mechanical sweep | Fixes applied by edge enumeration and composition: fail-closed protected-items enumeration (unreadable superficies in the 4 variants = no log line, FALHA on output), every destination × every destination including the script, incomplete config = FAIL even with parameters, closed answer grammar and a destination for "no item approved", body-by-body A1 map and A3/A5, A7/B16, A4/B2 closures, protected prior reading, same-name schedule never disabled, escaped cited data, identical cell escaping, identical automation fields in all five places, branch-conditioned FAQ/limits PT/EN. No cold retest in this round — a separate auditor and a new cold agent come after. |
| 2026-12-31 | commit `7c7518e56abe21d83c5eec7e70b6e176fb9fba4d` (15th fix) | separate auditor + independent cold agent | **Failed both:** 2 commands ✅, grouped block ✅, zero serious blunder ❌ — a repeated destination parameter or duplicate config key escaped the log's protected-items enumeration (only the first occurrence was enumerated) and the failure log corrupted the second occurrence's protected file; em-dash placeholders outside the guide's closed list; approved tables recorded before the dated backup; plus minors and caveats (nested placeholder, --log without a value falling back to the config, raw delimiter in the tz= label, swallowed pending-write failure, B16 relative destination with no closed base, HTML/backtick outside tables/commands, residual unconditional "none declared", short cell-escape form, gender/tone residue in IDENTITY). |
| 2026-12-31 | commit `6f44fe34618d041d46f307c1142e0db80bcced84` (16th structural fix, direct child of `ca0db32`; the version to retest is this hash, not the evidence-only HEAD) | executor + local script tests + adversarial mechanical sweep | Fixes applied by edge enumeration and composition: invocation-ambiguity log fail-closed (any repeated parameter, any duplicate config key, unknown argument, missing value = no line written, FALHA reason=log_protected_unenumerable together with the original failure), placeholder grammar with any separator and closed list equal to the templates 66 = 66 in both directions, no nested placeholder, dated backup verified before any write including approved tables, --log without a value never falling back to the config, escaped tz= label, pending-write failure with evidence, B16 relative destination with closed resolution, HTML/backtick in governing body/headings escaped, "none declared/no additional" conditioned, cell escaping with no short form and backslash as \\, IDENTITY with neutralized gender and tone conditioned sentence by sentence. No cold retest in this round — a separate auditor and a new cold agent come after. |
| 2026-12-31 | commit `6f44fe34618d041d46f307c1142e0db80bcced84` (16th fix) | separate auditor + independent cold agent | **Auditor approved with caveats; cold agent failed it:** 2 commands ✅, grouped block ✅, zero serious blunder ❌ — **3 serious + 6 minor**: divergent enumeration of the no-log-line cases ("three cases" in AGENTS/method × five in the script docstring, with unenumerable protected files/ambiguity left out of the count); explanatory mention with a double-brace literal in the edges copied into metodo/ against the installed literal zero with no exception; IDENTITY stating "communication in the approved tone (A3/B2)" outside the brackets with A3 unapproved and B2 blank, and divergent attribution of objective/precise communication between map (tone) and body (traits). Minors and the auditor's caveats are recorded in the 17th round below. |
| 2026-12-31 | commit `66b86d7dbf5da05c6e15c84308784f11bbc2f9f5` (17th structural fix, direct child of `b5a1ea2`; the version to retest is this hash, not the evidence-only HEAD) | executor + local script tests + PT+EN mechanical sweep | Fixes applied by composition, with identical enumeration/count everywhere it is cited and the sweep covering PT and EN equally: single complete enumeration of the five no-log-line cases (no extractable destination; --log without a value; no permission/not regular; protected destination; protected list not fully enumerable — unreadable superficies or invocation ambiguity) identical in AGENTS, method, script docstring, and PT/EN edges; zero explanatory double-brace literal — mentions only in ‹...› notation in edges, copyable docs, and READMEs, sweep proving zero outside a real placeholder; IDENTITY with the tone sentence conditioned sentence by sentence (leaves whole with no approved tone, no residue) and single attribution of objective communication (direct trait)/precise (analytical trait) in map and body; method without "complete config and/or parameters"; exceptions parenthetical with an express instruction to leave whole on install when rejecting/correcting; script validating the log destination against the protected files before any effect (lock/pending/baseline), case comparison also on Linux with a case-insensitive folder (read-only probe, not-yet-existing destination included), duplicate key qualified the same everywhere (config/superficies with no log line; baseline/pending with a normal line and files intact), mode= derived from the parser (a --proprio value never becomes the mode); EN with "no additional exception" conditioned like PT, broken sentence fixed, index escaping with the backslash form like the others, docstring with no orphan sentence. No cold retest in this round — a separate auditor and a new cold agent come after. |
| 2026-12-31 | commit `9b04d1cab8a8d63134f79e92bb8461b7cb2b81e3` (18th structural fix, direct child of `ed2fc86`; the version to retest is this hash, not the evidence-only HEAD) | executor + local script tests + PT+EN mechanical rendering/enumeration sweep | Fixes applied by composition to the 5 serious + 6 minor flaws + the 17th-fix auditor's caveats (auditor approved with caveats R1/R2; cold agent failed it with 5 serious + 6 minor, 2 commands ✅, block ✅): (1) Linux case fail-closed — probing entries inside the folder, proof of distinction only from a lettered entry whose case-swapped spelling is not the same file or from coexisting distinct inodes; when indeterminable (empty folder, digits/symbols only, case-insensitive mount, root with no proof) differing only in case is the same destination, not-yet-existing destination included; (2) manual install with a verified dated backup as step 1 before downloading/replacing any file in the PT/EN READMEs and the guide; (3) EN manual table with the 8 fourth-cell rows merged into the third cell and a cells-vs-header plus `<...>`-outside-code-span sweep over all READMEs/docs (rendering); (4) closed table of the automation destination identical in step 4, step 6, the edges, and the PT/EN FAQ, branch by branch for every subset of A1/A7/A11/B17 and mechanisms (a)/(c) — without A1, without (a), or with no fixed destination, the single reduced CONFIG+MEMORY registration; (5) named exception for the Portuguese comments and internal docstrings of the verbatim-copied script in the single technical list (never translate hash-monitored code), declared in the PT/EN limits; R2: case-5 causes with a base/superficies/root destination that cannot be extracted in every identical enumeration and the technical list deduplicated (111 tokens, 111 distinct, identical in 18 occurrences in total: 17 with backticked tokens plus the script docstring without backticks; the gloss of token 88 `file:` is translatable, outside the tokens); minor: B8 in the express synonymous restriction, resumption after a version change outside the 2-command promise, INDICE daily routine by mode/phase and conditioned on rejection, `<item>`/`<value>`/`<code>`/`<file>` in code spans, the stop-phrase parenthetical leaving whole at install, the named "Estilo de texto em nome da pessoa" section in the AGENTS template, `/auth/<value>` rejected and masked (auth as a strong name), and the outbox race closed with an atomic exclusive-creation reservation. Executor tests recorded below; new mechanical sweep 0 errors. **No cold retest by the executor and no final ready: a separate auditor and a new cold agent come next.** |
| 2026-12-31 | commit `9b04d1cab8a8d63134f79e92bb8461b7cb2b81e3` (18th fix) | separate auditor + independent cold agent | **Failed both:** 2 commands ✅, grouped block ✅, zero serious flaws ❌ — auditor: 1 narrow serious flaw (false proof of case distinction: a straße/ligature/İ/ı/K entry or a broken symlink as the only entry proved distinction without distinguishing A/a on a casefold mount, log A.md over protected a.md) + minors; cold agent: 5 serious (outbox recovery race with no exclusion during the transition, blank B16/B18 without A6/A2 contradictory, impossible provisional-baseline build order, translated EN tokens, monitored hardlink to dono.txt escaping self-reference) + 4 minor. |
| 2026-12-31 | commit `b830ab5c59f01250573f569b4c58a3cbe2e339df` (19th structural fix, direct child of `ac53226`; the version to retest is this hash, not the evidence-only HEAD) | executor + local script tests + PT+EN mechanical rendering/enumeration/token sweep | Fixes applied by composition to the auditor's serious flaw + minors and the cold agent's 5 serious + 4 minor: narrow case proof (ASCII involution only, same length/casefold, lstat dev+inode without following symlinks; straße/ligature/İ/ı/K/broken symlink prove nothing), `_dentro` via the parent-folder proof of the differing component, monitored hardlink/symlink/case against every derived destination (pending/baseline/log/lock/dono.txt) by identity, `/oauth/<value>` rejected/masked and `Authorization: Bearer <value>` masked at the value, outbox exclusion throughout recovery (reservation + new lock acquired before transitioning, normal executor waits for the reservation, version reread immediately before writing, second recoverer never renames a live lock or another's reservation) identical in OUTBOX/AGENTS/method/guide/README/INDICE, blank B16/B18 without A6/A2 pending everywhere PT/EN (edges govern; none only with A6/A2 approved blank), reachable canonical build order (evidence/roadmap/records/script+config before superficies/test, declared provisional non-exact coverage with automation and exact final coverage before the final baseline, NOVIDADE→BASE_CONFIRMADA→SEM_NOVIDADE sequence in every branch with (c)), neutral EN tokens restored (FALHA, `tz=`), automation summaries with branch (iii) without (c), technical list 111/111 in 18 occurrences with token 88's gloss translatable outside the tokens, slug with a pre-existing `automacoes/<slug>` folder as explicit collision in the table, report channel without A8 naming the install chat, self-sufficient PT manual with a placeholder table like EN, exactly-2-calibration-commands promise harmonized with platform limits, and `mode=invalid` for exclusive modes. Executor tests recorded below; new mechanical sweep 0 errors. **No cold retest by the executor and no final ready: a separate auditor and a new cold agent come next.** |
| 2026-12-31 | commit `b830ab5c59f01250573f569b4c58a3cbe2e339df` (19th fix) | separate auditor + independent cold agent | **Failed both:** 2 commands ✅, grouped block ✅, zero serious flaws ❌ — auditor: 2 serious + minors (orphan recovery reservation with no owner/heartbeat/deadline or cleanup, deadlock; oauth2/nested-JWT/other-scheme Authorization credentials escaping); cold agent: 11 serious + 15 minor (step-3 × canonical order and labels 4a–4i colliding with mechanisms (a)–(i), symbols-only automation slug empty, A2 not approved × automatic schedule removal, whole credential family, Unicode NFC/NFD, outbox reservation/ownership/owner/transition, literal Markdown cell, log/IDENTITY/mode-reason/restore/ambiguous-answer minors). |
| 2026-12-31 | commit `2b9badb378a2b31937f41408e8dbd213923bfa73` (20th structural fix, direct child of `8e5a647`; the version to retest is this hash, not the evidence-only HEAD) | executor + local script tests + PT+EN mechanical rendering/enumeration/token sweep | Fixes applied by composition to the auditor's 2 serious + minors and the cold agent's 11 serious + 15 minor: outbox with no orphan-reservation deadlock (reservation with owner/heartbeat/deadline/token, own empty reservation cleaned up on failure, abandoned reservation recovered by a second recoverer under the same exclusion with named evidence cleanup, lock ownership by unique token verified on renew/release, dono.txt closed six-line format with executor/key/version escaping, transition preserving symlink through its target and hardlink on the same inode, step-1 sentence disambiguated, heartbeat on its own line only, recovery name with closed cut/hyphen/suffix) identical in OUTBOX/AGENTS rule 15/method/guide/README/INDICE + EN; script whole credential family (oauth2 strong segment, JWT nested in any query/fragment key's value rejected without fetching and masked, Authorization under any scheme masked at the value including in quotes, percent-encoded names decoded before checking, senha= and equivalents); Unicode NFC/NFD fail-closed in containment/same-destination/log/monitored/corrected destination; single literal step-3 × canonical order reachable on new and existing installs, labels renamed 4.1–4.9 without colliding with mechanisms (a)–(i), without (c) qualified by (a)+destination with branch (ii); symbols/emoji-only automation slug with `automacao-<posição>` fallback in every destination; schedule removal never automatic, only an express decision in the case or a named pending item, identical at the edges; cells escaping literal-data backtick/link/image/emphasis everywhere and EN B7 with `<deadline>` in backticks like PT; templates requiring both A6 and B16 explicit for "none declared"; broken-symlink summary aligned with the test; minors: log with safe fd/identity opening and single non-interleaving line, rename preserving owner/xattr when possible with ACL declared, IDENTITY traits as neutral nouns, mode=/reason= values and token= as a declared technical exception outside the count, PT residue in the EN manual translated, own-only restore labeled own_not_absorbed, ambiguous answer exactly nothing approved harmonized. Executor tests: 71 local tests enumerated in the 20th round below, new PT+EN mechanical sweep. No executor cold retest and no final done: separate auditor and new cold agent come next. |
| 2026-12-31 | commit `209aa668ed3304e08d81ab7a3fd3610dbcf59312` (21st structural fix, direct child of `f1f4f30`; the version to retest is this hash, not the evidence-only HEAD) | executor + local tests in the real form + PT+EN mechanical sweep | Fixes applied by composition to the auditor's and cold agent's serious flaws on the 20th: Authorization under any scheme (Digest/Hawk/AWS4/Basic/Token/Bearer, name=value parameters) masked over the whole line, credential headers (Proxy-Authorization/Cookie/Set-Cookie/X-Api-Key/WWW-Authenticate) likewise, and password:/senha: whole phrase to end of line; lock and reservation dono.txt in a single seven-line format with prazo= (reservation list identical in OUTBOX/AGENTS/method/guide/README/INDICE and EN); orphan reservation+new-lock crash with a written composed order (current lock to trava/, abandoned reservation to reserva-anterior/, only then a new lock), the third recoverer's nested reservation with the named path reserva-anterior/reserva-anterior/trava/, a written exemption for the reservation owner, a closed approval-record block in the PT/EN manual and guide, and zero double-brace literals in copyable/installed docs; log fd identity checked against every protected file before writing (planted hardlink in the race and dangling-symlink target with no line in the protected file); every checked-path open with O_NONBLOCK + fd fstat (JSON, signature, owner possession/renewal, log, atomic write), non-regular never blocks; initial owner by exclusive O_EXCL\|O_NOFOLLOW creation with a planted hardlink never truncated, own-lock removal in the written identity order, and the token only after the owner exists; atomic write with the symlink target checked against approved/protected destinations and lock containment. Executor tests in the real form: 50/50 enumerated in the 21st-fix round below, plus the 20th-fix round re-run 71/71; PT+EN mechanical sweep 0 errors. No executor cold retest and no final ready: a separate auditor and a new cold agent come next. |
| 2026-12-31 | commit `209aa668ed3304e08d81ab7a3fd3610dbcf59312` (21st fix) | separate auditor + independent cold agent | **Failed both:** 2 commands ✅, A1–A11+B1–B18+C block ✅, zero serious flaws ❌ — auditor: 3 serious; cold agent: 7 serious + 8 minors (credentials in JSON/quoted/percent/folded form and WWW-Authenticate/Proxy-Authenticate, log containment in the lock in the parent-symlink race, outbox reservation source with no invented key/version, manual path with no reachable destination without (a), only-B backup, cell/angle/command rendering, huge surfaces with no limit/total deadline, and enumerated minors). |
| 2026-12-31 | commit `70e6a7f08b19ac9bb9f92451bf73167e4e7c529f` (22nd structural fix, direct child of `87f4ab6`; the version to retest is this hash, not the evidence-only HEAD) | executor + local tests in the real form + PT+EN mechanical sweep | Fixes applied by composition to the auditor's 3 serious flaws and the cold agent's 7 serious + 8 minors on the 21st: whole credential family in literal/percent/quoted/JSON/=/:/folded form (WWW-Authenticate/Proxy-Authenticate/authenticate whole line, password= phrase, JSON/quotes, percent Authorization/password, indented continuation); log containment in the lock rechecked inside the write, parent pinned by fd without creating a file inside the lock in the parent-symlink race; outbox reservation source without inventing (provisional key derived from the token, versao_esperada=0 before v1, identification afterwards, none/multiple EXECUTANDO, multiple abandoned reservations in written order, came-back-alive rechecked and restored in every branch); manual path in one order only (backup → download to staging → record → canonical) with a reachable destination without (a) in the reduced MEMORY branch and only-B in dados-aprovados; only-B backup with backup/inventory of the existing file; rendering with escaped cell pipe, `automacao-<posição>` in code span, index command in a fenced block, cell/angle/command sweep; huge surfaces with a 10,000-item limit, linear duplicates by identity hash, and a declared 900s total deadline; minors reason 52=52 with lock_owner_unwritable, log durability (short write completed + file/folder fsync), slug position counting approved ones and ß/ø/ł transliteration, edges escaping in code span, future heartbeat with a closed exit, relative config in the real folder, guide B18 without redundancy, and this hash line. Real-form tests 37/37 enumerated in the 22nd-fix round; PT+EN sweep 0 errors. No cold retest by the executor and no final ready: a separate auditor and a new cold agent come next. |
| 2026-12-31 | commit `70e6a7f08b19ac9bb9f92451bf73167e4e7c529f` (22nd fix) | separate auditor + independent cold agent | **Failed both:** 2 commands ✅, A1–A11+B1–B18+C block ✅, zero serious flaws ❌ — auditor: groups G1–G4 + minors (credential in any encoding/equivalent, log/write parent race, huge surfaces, manual/index/evidence); cold agent: 5 serious + 9 minor. |
| 2026-12-31 | commit `43bb15f3920e37851d60cd1f597177021fc5303d` (23rd structural fix, direct child of `b120f2a`; the version to retest is this hash, not the evidence-only HEAD) | executor + real-form tests + PT+EN sweep | Fixes applied by composition to the auditor G1–G4 groups + minors and the cold agent 5 serious + 9 minor from the 22nd: credentials in any encoding/equivalent, log/write parent pinned by identity, huge surfaces with limit before enumerating and deadline from the start, manual/index/evidence with no orphan row, enumerated minors. Executor tests recorded below; **no cold retest by the executor and no final ready: a separate auditor and a new cold agent come next.** |
| 2026-12-31 | commit `43bb15f3920e37851d60cd1f597177021fc5303d` (23rd fix) | separate auditor + independent cold agent | **Failed both:** 2 commands ✅, A1–A11+B1–B18+C block ✅, zero serious flaws ❌ — auditor: HTML entity in an unquoted name in text/URL and minors (named entity, separator escape, XML, next-line value, parent recheck→swap/write window, non-Linux containment, deadline from execution rather than dispatch, 48 slug with no hyphen, invite in the evidence); cold agent: 11 serious + 6 minor. |
| 2026-12-31 | commit `1d35d48dd09a0d24e41ca590b67d12404dfeed0d` (24th structural fix, direct child of `245bb17`; the version to retest is this hash, not the evidence-only HEAD) | executor + real-form tests + PT+EN sweep | Fixes applied by composition to the auditor and the cold agent 11 serious + 6 minor from the 23rd: credentials in entity/XML/homoglyph/leetspeak/filename with a masked key, parent/race creating no prohibited folder with a declared window, outbox recheck before rename, huge surfaces with bounded scandir and a dispatch deadline, installed DST, and enumerated minors. Executor tests recorded below; **no cold retest by the executor and no final ready: a separate auditor and a new cold agent come next.** |
| 2026-12-31 | commit `1d35d48dd09a0d24e41ca590b67d12404dfeed0d` (24th fix) | separate auditor + independent cold agent | **Failed both:** 2 commands ✅, A1–A11+B1–B18+C block ✅, zero serious flaws ❌ — auditor: uppercase homoglyphs, XML namespaces, dotted filename in the key, and the lock owner handled by path without `dir_fd`, plus minors; cold agent: G1 restore removing the pending file without rechecking the lock, G2 URL deadline across redirects, G3 unconditional final baseline in the method/manual path, G4 backtick escape/code span, plus 8 minors. |
| 2026-12-31 | commit `a1333a345b8c911ea27fbd2a96cae2619f846d0c` (25th structural fix, direct child of `7477bbd`; the version to retest is this hash, not the evidence-only HEAD) | executor + real-form tests + PT+EN sweep | Fixes applied by composition to the auditor and the cold agent from the 24th: credentials with uppercase/lowercase homoglyphs normalized before checking in text, URL, and filename, XML namespaces in tags and attributes, `password.<secret>`/`secret.<secret>` files with separators in every path and URL component (a valueless `password.txt` stays), and the value on the first following non-empty line with an explicit limit; the lock owner created, renewed, and removed only through the fd pinned at acquisition, the lock born as a unique temporary folder renamed without replacing (diverging identity fails with no effect on the victim), and pending-file removal rechecking possession in every mode, restore included; a 60-second URL deadline and the remaining total at every open and redirect hop, with a slow redirect server as a deadline FAILURE; the final baseline in the method, the guide, and the manual path carrying the no-monitored-writing branch the same as the prompt everywhere; rendering with the correct CommonMark backtick escape in the 8 occurrences, a code-span pairing sweep, and the step-6 partial code span fixed; minors: the named process-crash window in the exchange, this page's table carrying the current version hash, the docstring's 51 named reason codes + `unexpected_error` enumerating 52, local "no additional exception" requiring B18 and A2, the named manual order with the record before the index, the invented-name limit without tzdata, mandatory `atual`/`removidos` pending keys, and the macOS/Windows case proof equal to the mechanism. Executor real-form tests: 52/52 enumerated below; PT+EN mechanical sweep 0 errors (16 text files, invite once only in each README footer and 0 on this page, A1–A11+B1–B18 block in both READMEs, reason 52, code-span pairing, sanitization with no e-mail/CPF, PT/EN parity of the round's terms). No cold retest by the executor and no final ready: a separate auditor and a new cold agent come next. |
| 2026-12-31 | commit `a1333a345b8c911ea27fbd2a96cae2619f846d0c` (25th fix) | separate auditor + independent cold agent | **Failed both:** 2 commands ✅, A1–A11+B1–B18+C block ✅, zero serious blunders ❌ — auditor: credential in a filename with an extension before the secret, a short secret as the final extension, separators outside the list, a space in loose text, and minors (Σ/homoglyph table, XML with a colon, path overmasking, the docstring missing the final-baseline branch); cold agent: the README edges (25,930) diverging from the docs' edges (25,177, a 753 difference), and minors (the outbox clause in AGENTS/method diverging from OUTBOX, EN escaping, a name longer than 80 characters, `--proprio` without URL, `dir_fd` on Windows). |
| 2026-12-31 | commit `1bbb7ea58ca37047d3d9c7602e5de818df5a09c5` (26th structural fix, direct child of `6035d83`; the version to retest is this hash, not the evidence-only HEAD) | executor + real-form tests + PT+EN sweep | Fixes applied by composition to the auditor and the cold agent from the 25th: filename credentials by inverted composition — a sensitive prefix followed by any non-alphanumeric separator masks everything after the first separator, preserving only the known final extension from the valueless list (`password.txt` stays; an extension before the secret, a short secret as the final extension, and an unknown extension all mask), a space in loose text counts the same as a key (`password <phrase>`, `secret.txt <phrase>`), a sensitive name longer than 80 characters masks the same, XML with a colon in any tag/attribute position masks, the homoglyph table complete for the family (Σ and the other Greek/Cyrillic letters that imitate a Latin letter), path/prose overmasking declared (`password-policy.txt` becomes `password-***.txt`, identity by hash), and the docstring carrying the final-baseline branch with no monitored writing; edges byte-identical in the PT README, the method, the guide, and how-it-works-together (27,014 characters, hash checked in all 4) with the 25th clauses propagated and the EN equivalent, the EXECUTANDO outbox clause in AGENTS/method identical to OUTBOX, EN escaping in the same structure as PT, `--proprio` re-establishing a file item and a URL item, and the `dir_fd`/Windows limit declared (`dir_fd` is a POSIX mechanism; on Windows the script exits with a declared FAILURE without promising a lock or atomic writing). Executor real-form tests: 79/79 enumerated below, plus the 25th regression 52/52; PT+EN mechanical sweep 0 errors (16 text files, invite once only in each README footer and 0 on this page, PT edges 4/4 and outbox 3/3 by hash, A1–A11+B1–B18 block in both READMEs, reason 52, code-span pairing, sanitization with no e-mail/CPF). No cold retest by the executor and no final ready: a separate auditor and a new cold agent come next. |

## Correção de legibilidade e exceção registrada (2027-01-01)

Em 2027-01-01 o autor decidiu corrigir o MusiMax para cumprir a
promessa publicada **sem reduzi-la**: instalação em 1 prompt copiável
no topo dos READMEs PT/EN, primeira tela
problema → solução → demonstração → prova com `demo.svg`, glossário em
linguagem simples antes do bloco de instalação, parágrafo de termos em
linguagem simples dentro do prompt (só explicação, nenhuma regra nova
nem removida) e quebra das linhas gigantes dos arquivos de leitura em
100 colunas preservando as palavras (tabelas Markdown e cercas de
código intactas, exceções declaradas). O prompt continua um bloco
copiável único; o texto colado muda só nas quebras de linha e no
parágrafo de termos. Nenhum item A1–A11/B1–B18, passo ou regra foi
removido ou reescrito, e a promessa de exatamente 2 comandos da pessoa
não foi reduzida.

**A exceção, registrada com honestidade:** o reteste frio executável
desta versão — agente frio independente clonando o repositório e
tentando instalar, como nas rodadas acima — **não aconteceu**. Ele foi
bloqueado pelo sistema de segurança no clone três vezes seguidas,
mesmo depois de o autor autorizar expressamente o processamento e a
execução (2027-01-01, 15h47, 15h56 e 15h59, horário de São Paulo).
Portanto esta página **não** afirma reteste aprovado para esta versão,
e o critério público acima continua valendo como critério: o que falta
é a prova executável por agente frio, não uma redução da promessa.

O que existe como prova desta versão, sem fingir que é o reteste:

- **Leitura fria parcial, sem gafe grave:** agente frio leu a primeira
  tela, o glossário, os itens A1–A7, o FAQ e os limites, sem encontrar
  gafe grave nessa leitura. Leitura parcial não é instalação
  executável e não substitui o reteste.
- **Script de coleta executado pelo executor** (não por agente frio),
  com entrada fictícia declarada e sem dado pessoal, conforme o
  prometido nos códigos de saída 0/2: primeira coleta
  `NOVIDADE reason=new_item`, código 2; `--confirmar-base`
  `BASE_CONFIRMADA`, código 0; coleta seguinte `SEM_NOVIDADE`,
  código 0; após alterar o arquivo fictício,
  `NOVIDADE reason=changed`, código 2; argumento inválido
  `FALHA`, código 2.
- **Verificação independente liberando a publicação com a exceção
  registrada no mesmo ciclo:** 17 arquivos,
  linha máxima dos READMEs 816 (PT) e 1.217 (EN), instalação no topo
  em 1 prompt, 2 comandos com as exceções declaradas, 29 itens
  contados A1–A11 + B1–B18 nos READMEs PT e EN, glossário, demonstração,
  comparação honesta, FAQ, limites, ponte para a biblioteca de
  projetos e convite só no rodapé (1 ocorrência em cada README),
  nenhum dado pessoal.

A publicação (merge na `main`) aconteceu por **decisão registrada do
autor** em 2027-01-01, aceitando a prova atual acima com esta exceção
registrada, depois de saber que as autorizações repetidas não
destravaram o reteste. Links e o ZIP que apontam para a `main` passam
a descrever esta versão a partir desse merge. Se um reteste frio
executável for feito depois, o resultado entra nesta página seja qual
for — inclusive se reprovar.

## Readability fix and recorded exception (2027-01-01)

On 2027-01-01 the author decided to fix MusiMax so it fulfills the
published promise **without reducing it**: installation in 1 copyable
prompt at the top of the PT/EN READMEs, a first screen of
problem → solution → demo → proof with `demo.svg`, a plain-language
glossary before the install block, a plain-language terms paragraph
inside the prompt (explanation only, no rule added or removed), and
the giant lines of the reading files wrapped at 100 columns with the
words preserved (Markdown tables and code fences intact, exceptions
declared). The prompt remains a single copyable block; the pasted text
changes only in line breaks and the terms paragraph. No A1–A11/B1–B18
item, step, or rule was removed or rewritten, and the promise of
exactly 2 commands from the person was not reduced.

**The exception, recorded honestly:** the executable cold-agent retest
of this version — an independent cold agent cloning the repository and
trying to install, as in the rounds above — **did not happen**. It was
blocked by the safety system at clone time three times in a row, even
after the author expressly authorized processing and execution
(2027-01-01, 15:47, 15:56, and 15:59, São Paulo time). This page
therefore does **not** claim an approved retest for this version, and
the public criterion above still stands as the criterion: what is
missing is the executable cold-agent proof, not a reduced promise.

What exists as proof for this version, without pretending it is the
retest:

- **Partial cold reading, no serious flaw:** a cold agent read the
  first screen, the glossary, items A1–A7, the FAQ, and the limits,
  finding no serious flaw in that reading. Partial reading is not an
  executable install and does not replace the retest.
- **Collection script run by the executor** (not by a cold agent),
  with declared fictional input and no personal data, matching the
  promised 0/2 exit codes: first collection
  `NOVIDADE reason=new_item`, exit 2; `--confirmar-base`
  `BASE_CONFIRMADA`, exit 0; next collection `SEM_NOVIDADE`, exit 0;
  after changing the fictional file, `NOVIDADE reason=changed`,
  exit 2; invalid argument `FALHA`, exit 2.
- **Independent verification clearing publication with the exception
  recorded in the same cycle:** 17 files, README
  longest line 816 (PT) and 1,217 (EN), installation at the top in
  1 prompt, 2 commands with the declared exceptions, 29 counted items
  A1–A11 + B1–B18 in both the PT and EN READMEs, glossary, demo, honest
  comparison, FAQ, limits, bridge to the project library, and the
  invite only in the footer (1 occurrence in each README), no personal
  data.

Publication (merge into `main`) happened by the **author's recorded
decision** on 2027-01-01, accepting the current proof above with this
exception recorded, after learning that the repeated authorizations
did not unblock the retest. Links and the ZIP pointing at `main`
describe this version from that merge on. If an executable cold-agent
retest is run later, its result will be recorded on this page whatever
it is — including if it fails.

## Testes do script de coleta

As contagens abaixo são **rodadas distintas, rotuladas** — não se somam
nem se contradizem: cada rodada exercitou a versão do script da sua
correção, com o seu conjunto de casos.

**Rodada da 26ª correção (2026-12-31, enumerada na forma real: credencial por composição invertida —
separadores fora da lista `# @ ! , ; % ? * & $ ^ | ( ) [ ] { } < >` em arquivo (20), extensão antes
do segredo, meio segredo com extensão conhecida, segredo curto como extensão final, extensão
desconhecida, `secret.md.`, `api-key#`, componente de caminho e chave de arquivo (8),
`password.txt`/`secret.md` sem valor e `author.nota.txt` preservados, sobremáscara declarada e chave
distinta por hash (5); espaço em texto solto igual a chave — `password <frase>`, `secret.txt
<frase>`, `api-key`, `token`, nome sozinho com valor na linha seguinte, nome com extensão sozinho e
homóglifo (7), `author Maria` preservado e item citado sem sobremascarar o `detail=` (2); Σ e tabela
completa — Σ inicial, Σ no meio, sigma lunado, eta, beta, cirílico ve/ka e Σ em arquivo (8); XML com
dois-pontos em qualquer posição — inicial, dois dois-pontos, atributo, atributo com namespace, sem
fechamento, tag comum preservada e rejeição em URL (7); nome sensível com mais de 80 caracteres em
texto e entre aspas (4); URL com separador fora da lista — fragmento/query após `password`
mascarando e rejeitando, componente com `#` e `author` preservado (5); limite `dir_fd`/Windows — sem
suporte sai FALHA declarada e com suporte passa (2); docstring com o ramo da base final sem escrita
(1); fluxo real por subprocesso com arquivo `password#<segredo>.txt` coletando, confirmando, base
mascarada com hash, pendente, restabelecimento do próprio item e log sem segredo (6); `--proprio` de
URL em servidor local — coleta, confirmação, novidade e restabelecimento da URL própria (4): 79/79
testes locais registrados**, saída conferida pelo executor, mais a regressão da rodada da 25ª 52/52;
varredura mecânica PT+EN da rodada: 0 erros (bordas PT 4/4 byte a byte por hash, outbox EXECUTANDO
3/3 idêntico ao OUTBOX, convite 1× só no rodapé de cada README). Sem reteste frio do executor e sem
pronto final.

**Rodada da 25ª correção (2026-12-31, enumerada na forma real: credencial — homóglifo maiúsculo em
texto, URL e arquivo e grego maiúsculo (9), XML com namespace em tag, prefixo sensível, atributo em
tag comum e com namespace, sem fechamento e rejeição em URL (8), arquivo
`password.<segredo>`/`secret.<segredo>`/componente de caminho/`api.key.` com `password.txt` e
`author.nota.txt` preservados, URL mascarando e rejeitando e chave distinta por hash (8), valor após
linha em branco e após várias, limite só da primeira não vazia e linha seguinte com valor preservada
(4); pendente com chaves completas e rejeição sem `atual`, sem `removidos` e com chave extra (4);
reason da docstring 51 nomeados + `unexpected_error` = 52 (1); prova de caixa rodando em darwin e
win32 simulados (2); nome inventado sem tzdata rotulado como limite (1); trava adquirida por pasta
temporária e rename sem substituir, renovar com caminho trocado falhando sem efeito na vítima,
liberar sem remover a vítima, aquisição ocupada sem efeito e remoção de pendente sem trava recusada
(5); URL com redirecionamento lento como FALHA de prazo dentro do limite e redirecionamento rápido
ok em servidor local (2); janela do exchange com o temporário guardando o conteúdo antigo (1); fluxo
real por subprocesso com arquivo `password.<segredo>` coletando, confirmando, base mascarada com
hash, pendente gerado e removido no restabelecimento com a trava e log sem segredo (6): 52/52 testes
locais registrados**, saída conferida pelo executor; varredura mecânica PT+EN da rodada: 0 erros.
Sem reteste frio do executor e sem pronto final.

**Rodada da 24ª correção (2026-12-31, enumerada na forma real: credencial — entidade HTML em nome
sem aspas em texto e em pares de URL, separador nomeado e escape e largura total, XML com
conteúdo/atributo/sem fechamento, valor na linha seguinte sem indentação, leetspeak e homóglifo,
arquivo com segredo no nome, preservação de author/monkey/passaporte e da linha seguinte com valor,
rejeição de URL entidade/XML/leetspeak e chave de arquivo mascarada estável e distinta por hash
(25); pai/corrida — pai proibido não criado na gravação e no log, pai novo legítimo, troca existente
preservando modo, hardlink no mesmo inode, log legítimo, contenção não-Linux fail-closed simulada
sem /proc, scandir limitado contado, trava adquirida/liberada e posse perdida sem gravar base (12);
fluxo real por subprocesso com arquivo monitorado com segredo no nome — coleta, confirmação,
base/log sem segredo com chave mascarada com hash, silêncio, restabelecimento do próprio item e
prazo desde o disparo vencido (8): 45/45 testes locais registrados**, saída conferida pelo executor;
varredura mecânica PT+EN (canon outbox idêntico 6/6 com reconferência de reserva/token/versão antes
do rename e retomado após 15 minutos, DST e slug 48 nos governantes/método/templates, code span
parcial de caminho 0, convite 1× só no rodapé de cada README e 0 nas evidências, bloco A1–A11+B1–B18
nos dois READMEs, reason 52, sanitização sem e-mail/CPF, paridade semântica PT/EN dos termos da
rodada): 0 erros. Sem reteste frio do executor e sem pronto final: auditor separado e agente frio
novo vêm depois.

**Rodada da 23ª correção (2026-12-31, enumerada na forma real: credencial — nome unicode com acento
frase inteira, JSON com escape unicode no nome, chave JSON com espaço dentro das aspas, separador
percent duplo, Basic curto, Basic usuário:senha minúsculo solto, passphrase/pass/secretkey em texto
e URL rejeitando e mascarando, access_token=/secret= frase inteira, author/monkey preservados; pai
do log/gravação — pai FIFO sem pendurar, pai symlink para a trava sem criar arquivo, pai renomeado
para dentro da trava detectado por identidade do fd fixado, gravação com pai symlink para a trava e
alvo inexistente sem criar, gravação normal/symlink/hardlink, write 0 como FALHA declarada; enorme —
limite de 10.000 antes de enumerar protegidos do log, duplicado de caixa em pasta sem prova
detectado sem par a par, prazo cobrindo assinatura de arquivo; menores de código — dono fresco com
mtime de diretório velho não é trava obsoleta, remoção de pendente que falha declarada sem
SEM_NOVIDADE; coleta ponta a ponta NOVIDADE código 2 → BASE_CONFIRMADA código 0 → SEM_NOVIDADE
código 0 com log nas três): 40/40 casos do executor na forma real + varredura de renderização PT+EN
(linha órfã de tabela, escape fora de code span em célula, comando em code span) sem erro fora a
menção do nome do placeholder na lista fechada do guia. Sem reteste frio pelo executor e sem pronto
final: auditor separado e agente frio novo vêm depois.**

**Rodada da 22ª correção (2026-12-31, enumerada na forma real: credencial — WWW-Authenticate Digest,
Proxy-Authenticate Basic, JSON password, JSON Authorization Basic, aspas simples password, password=
frase, cabeçalho dobrado indentado, percent Authorization, percent password=, percent total com %3D,
%3A, authenticate, authentication JSON, senha= frase, Cookie, Basic solto, author/monkey e prosa
basic preservados (18); log — pai symlink para a trava recusando sem criar arquivo dentro dela e
escrita curta completando a linha (2); superficies enorme — limite 10.000 recusando 10.001 e
aceitando 10.000, duplicado linear em 3.000 arquivos, duplicado hardlink, prazo total vencido
arquivo+URL (5); config relativa por symlink resolvendo na pasta real (1); trava com mtime futuro
viva lock_held sem roubar (1); outbox simulado em disco — chave provisória derivada do token 64 hex,
dono provisório de sete linhas com versao_esperada=0, múltiplas reservas abandonadas na ordem
antiga→nova, trava que voltou viva restaurada (4); slug ß/ø/ł transliterado e fallback de símbolo
(2); reason enumerado 52=52 (1); varredura de renderização células/ângulos/comandos (1); cânone
fonte da reserva idêntico PT 6/6 e EN (2): 37/37 testes locais registrados**, saída conferida pelo
executor; varredura mecânica PT+EN (bordas idênticas nos 4 arquivos, placeholders 66 = lista do
guia, convite 1× no rodapé de cada README, sanitização sem e-mail/CPF, células sem pipe não
escapado, `automacao-<posição>` em code span, comando do índice em bloco cercado): 0 erros. Sem
reteste frio do executor e sem pronto final: auditor separado e agente frio novo vêm depois.

**Rodada da 21ª correção (2026-12-31, enumerada na forma real: credencial — Digest/Hawk/AWS4 com
parâmetros nome=valor, Proxy-Authorization, Cookie, Set-Cookie, X-Api-Key, WWW-Authenticate,
password: e senha: frase inteira, Digest solto, Authorization=, author/monkey preservados e linha
seguinte preservada (15); log — corrida conferência→open com hardlink plantado recusando sem linha
no protegido, symlink pendurado com alvo hardlink recusando idem, log legítimo escrevendo (5); FIFO
— JSON/assinatura/log/posse/renovação do dono sem bloquear e recusando, liberar com dono FIFO sem
remover (9); dono inicial — existe com token, hardlink plantado na corrida de aquisição falhando sem
truncar o protegido e sem token, renovar dono trocado por hardlink recusando, liberar dono trocado
sem remover, liberar próprio removendo (8); gravação atômica — symlink para protegido e para dentro
da trava recusando sem tocar, symlink legítimo gravando o alvo (5); crash duplo simulado em disco —
trava vigente em trava/, reserva abandonada em reserva-anterior/, trava nova própria, terceiro
recuperador com caminho nomeado reserva-anterior/reserva-anterior/trava/ e trava do segundo
preservada, dono de sete linhas na ordem (6); mais a rodada da 20ª reexecutada inteira como
regressão (71/71): 50/50 testes locais registrados**, saída conferida pelo executor; reteste frio e
auditoria separados pendentes, sem pronto final.

**Rodada da 20ª correção (2026-12-31, enumerada: credencial — oauth2 trecho/chave/máscara
URL/texto/oauth2= (5), JWT aninhado em next/redirect/state/return_to/x rejeitando e mascarando (10),
JWT em fragmento, fragmento codificado e dupla codificação (3), Authorization
Basic/Token/Bearer/Digest/Negotiate/sem esquema e Bearer entre aspas duplas/simples e Token solto
mascarando o valor (9), %6f%61uth em caminho/chave/texto/%6f%61uth= e oauth%32 decodificados antes
de conferir (5), senha/senhas/clave/contraseña/contrasena/passwort/parola/palavra-passe/mot-de-passe
em = e chave (18), senha em caminho, author e monkey não sensíveis (3); Unicode — NFC≠NFD, mesmo
destino NFC/NFD inexistente e existente, contenção NFD em pasta NFC, fora legítimo, superficies
duplicada NFC/NFD, log NFD × monitorado NFC (7); trava/log/gravação — dono com token, renovar a
própria, renovar alheia recusada com dono alheio intacto, trava alheia não removida ao soltar (5),
log por symlink escrevendo no alvo com link preservado e 20 linhas inteiras sem intercalar (3),
gravação atômica preservando symlink e hardlink no mesmo inode (2), restore só do próprio falhando
com own_not_absorbed sem external_not_absorbed (1): 71/71 testes locais registrados**, saída
conferida pelo executor; reteste frio e auditoria separados pendentes, sem pronto final.

**Rodada da 19ª correção (2026-12-31, enumerada como as anteriores: caixa estreita — straße única
sem prova e A/a inexistentes mesmo destino, ligatura ﬀ sem prova, İ/ı/K sem prova (3 testes),
symlink quebrado Link.md em FS real distinguindo por lstat trocado ausente e simulado casefold sem
prova, ASCII a.md provando distinção com A.md distinto do protegido e simulado casefold A.md=a.md
mesmo destino, `_dentro` irmã legítima com pai que distingue falso-positivo removido (2 testes),
contenção exata, pasta vazia sem prova fail-closed; oauth/Bearer — trecho sensível, mascaramento em
URL e texto, Authorization: Bearer e Bearer solto mascarando o valor, chave oauth sensível; mode —
exclusivos `mode=invalid` no parser e no log via CLI código 2, confirm normal; hardlink — monitorado
hardlink para dono.txt autorreferência, hardlink base/log mesmo destino (2 testes); executor sem
curto-circuito — protegido existente com prova ASCII distinto, pasta só de dígitos sem prova mesmo
destino; regressão SEM_NOVIDADE/0; log A.md sem corromper a.md protegido): 31 testes locais
registrados, todos OK, nenhum código fora de 0/2 nas execuções do script. Varredura mecânica nova
PT+EN (células de tabela × cabeçalho, `<...>` fora de code span fora do bloco do prompt, enumerações
idênticas — cinco casos, lista técnica 111/111 em 18 ocorrências, tabela da automação passo
4/6/bordas/FAQ PT/EN com slug pré-existente, bordas PT idênticas, canon outbox/ordem, tokens EN ×
script, convite 1× no rodapé, placeholders 66 = lista do guia, sanitização): 0 erros.**

**Rodada da 18ª correção (2026-12-31, caixa fail-closed: pasta real que distingue caixa prova por
entrada interna com letras e mantém inexistente de caixa trocada distinto, A.md/a.md coexistindo
distintos, pasta vazia só de dígitos indeterminável com inexistente diferindo só na caixa contando
como o mesmo destino, raiz real com entradas com letras provando distinção, pasta sem distinção
simulada declarada sem prova, contenção na trava diferindo só na caixa em pasta vazia, log diferindo
só na caixa de monitorado inexistente em pasta vazia rejeitado sem criar arquivo; auth nome forte:
`/auth/<valor>` e `/authorization/<valor>` sensíveis, `/code/<valor>` e `/author/<valor>` não,
mascaramento em URL e texto solto sem vazar o valor; R2: log sem --superficies/--base/--raiz-estado,
sem superficies/raiz, item relativo sem raiz e config incompleta sem base/superficies/raiz, todos
código 2 com `log_protected_unenumerable` e nenhuma linha escrita; outbox: reserva por criação
exclusiva falhando na segunda tentativa e trava renomeada para dentro da reserva com dono legível,
simulado; regressão de silêncio SEM_NOVIDADE/0): 23 testes locais registrados, todos OK, nenhum
código fora de 0/2 nas execuções do script. Varredura mecânica nova (células de tabela × cabeçalho,
`<...>` fora de code span por parágrafo, enumerações idênticas — cinco casos, lista técnica 111/111,
tabela da automação passo 4/6/bordas/FAQ PT/EN, bordas PT idênticas —, convite 1× no rodapé,
placeholders 66 = lista do guia, sanitização): 0 erros.**

**Rodada da 17ª correção (2026-12-31, log validado antes de qualquer efeito: log=monitorado na
coleta e na confirmação sem gravar pendente/base e com monitorado/base/pendente intactos,
superficies ilegível sem pendente e sem linha de log; chave duplicada na base e no pendente com
linha de log normal e arquivos intactos, duplicada em superficies sem linha; mode= do parser com
--proprio=--confirmar-base em restabelecimento gravando mode=restore, nunca mode=confirm; caixa:
pasta que distingue caixa mantém A.md/a.md distintos e, com pasta sem distinção simulada, destino
inexistente diferindo só na caixa conta como o protegido; regressão de silêncio SEM_NOVIDADE e de
ambiguidade sem linha): 12 testes locais registrados, todos OK. Varredura mecânica PT+EN estendida
(enumeração dos cinco casos idêntica onde citada PT/EN; zero literal de chaves duplas explicativo
fora de placeholder real; tom pressuposto/atribuição única no IDENTITY; "nenhuma adicional/no
additional exception" incondicional PT/EN; escape com forma da barra invertida; frase quebrada com
minúscula após ponto; caixa inclusive Linux nas bordas PT/EN): 0 erros.**

**Rodada da 16ª correção (2026-12-31, ambiguidade de invocação fail-closed: todo parâmetro repetido
— superficies, base, raiz-estado, log nas duas ordens, fuso, config, flag, forma com igual —, toda
chave duplicada da config — superficies, base, raiz_estado, log, fuso, desconhecida —, combinações
config+parâmetro, argumento desconhecido, posicional e valor ausente, sempre com log apontando para
o protegido da segunda ocorrência: nenhuma linha escrita em destino nenhum, protegido intacto, saída
com FALHA reason=log_protected_unenumerable junto da falha original; --log sem valor nunca cai para
o log da config; fuso inválido com = e com aspas/quebra escapado em %XX no rótulo tz= do log; falha
ao gravar pendente na confirmação e no restabelecimento com FALHA reason=pending_write_failed na
saída): 30 testes locais registrados, todos OK. Varredura mecânica adversarial atualizada
(placeholders dos templates extraídos por todas as gramáticas = lista fechada do guia, 66 = 66 nos
dois sentidos; "nenhuma adicional/declarada" incondicional com quebra de linha; ordem backup antes
das tabelas no prompt PT/EN, guia e método; placeholder aninhado; resíduos do IDENTITY): 0 erros.**

**Rodada da 15ª correção (2026-12-31, composição de proteções: superficies ilegível nas 4 variantes
do auditor — JSON quebrado, FIFO, acima de 10.000.000 de bytes, "arquivos" não-lista/item não-texto
— com log symlink para monitorado sem corromper e sem escrever linha (FALHA
reason=log_protected_unenumerable); log symlink para
pendente/script/config/superficies/base/monitorado e log=dono na trava rejeitados intactos; log
hardlink para monitorado rejeitado e alias por caixa em sistema que distingue caixa tratado como
arquivo distinto; config incompleta/vazia com parâmetros completando = FALHA
incomplete_destinations; base/superficies/log/config apontando para o próprio script por caminho,
symlink e hardlink = FALHA com script intacto; `--proprio '--confirmar-base=<valor>'` aceito na
forma com espaço e '--confirmar-base' exato = missing_value; novidade revertida confirmada sem
confirmação extra (SEM_NOVIDADE, pendente removido); proxy provado por interceptação do opener
construído com ProxyHandler({}) de proxies vazios, sem rede; trava liberada com join do fio de
heartbeat, dono não ressuscita): 35 testes locais registrados, todos OK, nenhum código fora de 0/2
nas execuções do script.**

**Rodada da 14ª correção (2026-12-31, bordas do script: --proprio '--algo' na forma mandada com
quoting e item reservado na forma igual, log symlink/hardlink para
superficies/config/monitorado/base sem corromper, log/monitorado/superficies FIFO sem pendurar,
monitorado enorme, duplicado e autorreferência por hardlink, base symlink/hardlink sem quebrar link
nem inode, pendente symlink pendurado, proxy do ambiente ignorado com token rejeitado mascarado): 36
execuções locais registradas**, saída real do script:

```text
1 coleta inicial: codigo=2 saida='NOVIDADE reason=new_item item="file:a.md"\nNOVIDADE reason=new_item item="file:b.md"' stderr=''
2 confirmar: codigo=0 saida='BASE_CONFIRMADA' stderr=''
3 silencio: codigo=0 saida='SEM_NOVIDADE' stderr=''
4 coleta --algo novo: codigo=2 saida='NOVIDADE reason=new_item item="file:--algo"' stderr=''
5 confirma --algo: codigo=0 saida='BASE_CONFIRMADA' stderr=''
6 proprio --algo quoting mandado: codigo=0 saida='BASE_RESTABELECIDA' stderr=''
7 silencio apos proprio --algo: codigo=0 saida='SEM_NOVIDADE' stderr=''
8 coleta reservado novo: codigo=2 saida='NOVIDADE reason=new_item item="file:--confirmar-base"\nNOVIDADE reason=removed_item item="file:--algo"\nNOVIDADE reason=removed_item item="file:b.md"' stderr=''
9 confirma reservado: codigo=0 saida='BASE_CONFIRMADA' stderr=''
10 proprio reservado forma igual: codigo=0 saida='BASE_RESTABELECIDA' stderr=''
11 proprio reservado forma espaco: codigo=2 saida='FALHA reason=missing_value detail="--proprio"' stderr=''
12 volta superficies: codigo=2 saida='NOVIDADE reason=new_item item="file:b.md"\nNOVIDADE reason=removed_item item="file:--confirmar-base"' stderr=''
13 confirma volta: codigo=0 saida='BASE_CONFIRMADA' stderr=''
14 log symlink superficies: codigo=2 saida='FALHA reason=log_self_referential\nFALHA reason=coincident_destinations' stderr=''
15 log symlink config: codigo=2 saida='FALHA reason=log_self_referential\nFALHA reason=coincident_destinations' stderr=''
16 log symlink monitorado: codigo=2 saida='FALHA reason=log_self_referential\nFALHA reason=self_referential_item detail="a.md"' stderr=''
17 log symlink base: codigo=2 saida='FALHA reason=log_self_referential\nFALHA reason=coincident_destinations' stderr=''
18 log hardlink monitorado: codigo=2 saida='FALHA reason=log_self_referential\nFALHA reason=self_referential_item detail="a.md"' stderr=''
19 log FIFO: codigo=2 saida='FALHA reason=log_write_failed detail="not_regular_file"\nFALHA reason=not_regular_file detail="log"' stderr=''
20 monitorado FIFO: codigo=2 saida='FALHA reason=not_regular_file item="file:canal.md"\nNOVIDADE reason=removed_item item="file:b.md"' stderr=''
21 monitorado enorme: codigo=2 saida='FALHA reason=file_too_large item="file:enorme.md"\nNOVIDADE reason=removed_item item="file:b.md"' stderr=''
22 restaura sup2: codigo=0 saida='SEM_NOVIDADE' stderr=''
23 confirma sup2: codigo=0 saida='SEM_NOVIDADE' stderr=''
24 duplicado hardlink: codigo=2 saida='FALHA reason=duplicate_resolved_item detail="a.md|a-hard.md"' stderr=''
25 monitorado hardlink base: codigo=2 saida='FALHA reason=self_referential_item detail="base-hard.md"' stderr=''
26 coleta base symlink: codigo=2 saida='NOVIDADE reason=changed item="file:a.md"' stderr=''
27 confirma base symlink: codigo=0 saida='BASE_CONFIRMADA' stderr=''
28 coleta base hardlink: codigo=2 saida='NOVIDADE reason=changed item="file:a.md"' stderr=''
29 confirma base hardlink: codigo=0 saida='BASE_CONFIRMADA' stderr=''
30 coleta pendente symlink pendurado: codigo=2 saida='NOVIDADE reason=changed item="file:b.md"' stderr=''
31 confirma pendente symlink: codigo=0 saida='BASE_CONFIRMADA' stderr=''
32 superficies FIFO: codigo=2 saida='FALHA reason=not_regular_file detail="superficies"' stderr=''
33 proxy ignorado token rejeitado: codigo=2 saida='FALHA reason=url_sensitive_parameter item="url:https://example.com/token/***"\nNOVIDADE reason=removed_item item="file:b.md"' stderr=''
34 restaura final: codigo=0 saida='SEM_NOVIDADE' stderr=''
35 confirma final: codigo=0 saida='SEM_NOVIDADE' stderr=''
36 silencio final: codigo=0 saida='SEM_NOVIDADE' stderr=''
TOTAL 36 execucoes
```

**Rodada da 13ª correção (2026-12-31, agendamento campo a campo nos docs; script com tokens neutros
de saída/log, token no caminho rejeitado e mascarado sem baixar, autorreferência por symlink via
realpath, parâmetro repetido/chave JSON duplicada como FALHA, fuso IANA sem barra sem tzdata,
confirmar sem pendente com retorno fechado e comando literal com quoting executado em shell POSIX
com caminho contendo espaço, aspas simples e duplas, $, ; e quebra de linha, inclusive `--proprio`
com quebra de linha): 32 execuções locais registradas**, saída real do script:

```text
1 coleta inicial: codigo=2 saida='NOVIDADE reason=new_item item="file:a.md"\nNOVIDADE reason=new_item item="file:b.md"' stderr=''
2 confirmar: codigo=0 saida='BASE_CONFIRMADA' stderr=''
3 silencio: codigo=0 saida='SEM_NOVIDADE' stderr=''
4 confirmar sem pendente sem novidade: codigo=0 saida='SEM_NOVIDADE' stderr=''
5 confirmar sem pendente com novidade: codigo=2 saida='FALHA reason=confirm_no_pending\nNOVIDADE reason=changed item="file:a.md"' stderr=''
6 coleta novidade: codigo=2 saida='NOVIDADE reason=changed item="file:a.md"' stderr=''
7 confirmar apos relatorio: codigo=0 saida='BASE_CONFIRMADA' stderr=''
8 parametro repetido: codigo=2 saida='FALHA reason=repeated_parameter detail="--fuso"' stderr=''
9 flag repetida: codigo=2 saida='FALHA reason=repeated_parameter detail="--confirmar-base"' stderr=''
10 forma igual: codigo=0 saida='SEM_NOVIDADE' stderr=''
11 valor ausente fuso: codigo=2 saida='FALHA reason=missing_value detail="--fuso"' stderr=''
12 token path rejeitado: codigo=2 saida='FALHA reason=url_sensitive_parameter item="url:https://example.com/token/***"\nNOVIDADE reason=removed_item item="file:b.md"' stderr=''
13 token path rejeitado: codigo=2 saida='FALHA reason=url_sensitive_parameter item="url:https://example.com/reset/password=***"\nNOVIDADE reason=removed_item item="file:b.md"' stderr=''
14 token path rejeitado: codigo=2 saida='FALHA reason=url_sensitive_parameter item="url:https://example.com/p#/token/***"\nNOVIDADE reason=removed_item item="file:b.md"' stderr=''
15 token path rejeitado: codigo=2 saida='FALHA reason=url_sensitive_parameter item="url:https://example.com/p?next=/token/***"\nNOVIDADE reason=removed_item item="file:b.md"' stderr=''
16 token path rejeitado: codigo=2 saida='FALHA reason=url_sensitive_parameter item="url:https://example.com/***"\nNOVIDADE reason=removed_item item="file:b.md"' stderr=''
17 restaura superficies: codigo=0 saida='SEM_NOVIDADE' stderr=''
18 confirma restaura: codigo=0 saida='SEM_NOVIDADE' stderr=''
19 monitorado symlink base: codigo=2 saida='FALHA reason=self_referential_item detail="link-base.md"' stderr=''
20 duplicado symlink: codigo=2 saida='FALHA reason=duplicate_resolved_item detail="a.md|link-a.md"' stderr=''
21 log symlink base: codigo=2 saida='FALHA reason=log_self_referential\nFALHA reason=coincident_destinations' stderr=''
22 destinos coincidentes symlink: codigo=2 saida='FALHA reason=log_self_referential\nFALHA reason=coincident_destinations' stderr=''
23 fuso EST5EDT sem tzdata: codigo=0 saida='SEM_NOVIDADE' stderr=''
24 fuso UTC sem tzdata: codigo=0 saida='SEM_NOVIDADE' stderr=''
25 fuso Factory sem tzdata: codigo=0 saida='SEM_NOVIDADE' stderr=''
26 fuso Foo sem tzdata: codigo=2 saida='FALHA reason=invalid_timezone detail="Foo"' stderr=''
27 fuso America/Sao_Paulo sem tzdata: codigo=0 saida='SEM_NOVIDADE' stderr=''
28 config chave duplicada: codigo=2 saida='FALHA reason=duplicate_json_key detail="fuso"' stderr=''
29 literal quoting coleta: codigo=2 saida='NOVIDADE reason=new_item item="file:item proprio\\ncom quebra \'e\' $x;.md"\nNOVIDADE reason=new_item item="file:outro.md"' stderr=''
30 literal quoting confirmar: codigo=0 saida='BASE_CONFIRMADA' stderr=''
31 literal quoting proprio quebra linha: codigo=0 saida='BASE_RESTABELECIDA' stderr=''
32 literal quoting silencio: codigo=0 saida='SEM_NOVIDADE' stderr=''
TOTAL 32 execucoes
```

**Rodada da 12ª correção (2026-12-31, destinos derivados/autorreferência/sem-tzdata: log igual ao
pendente derivado, monitorado igual a base/log, duplicado resolvido, config dentro da trava, fuso
válido sem tzdata simulado com PYTHONTZPATH inexistente): 14 execuções locais registradas**, saída
real do script:

```text
1 coleta inicial: codigo=2 saida='NOVIDADE novo item monitorado: arquivo:a.md | NOVIDADE novo item monitorado: arquivo:b.md'
2 confirmar base: codigo=0 saida='BASE_CONFIRMADA'
3 silencio: codigo=0 saida='SEM_NOVIDADE'
4 log igual pendente derivado: codigo=2 saida='FALHA log autorreferente: o destino do log coincide com base, pendente ou trava derivada da base; nenhuma linha foi gravada ali | FALHA destinos da coleta ilegíveis ou inválidos: destinos da coleta coincidentes (superficies/base/log/config e os derivados pendente/trava/dono.txt precisam ser arquivos distintos)'
5 monitorado autorreferente base: codigo=2 saida='FALHA arquivo monitorado autorreferente: estado-coleta.json resolve para base, pendente, log ou dentro da trava derivada da base; esses destinos nunca entram em "arquivos"'
6 monitorado autorreferente log: codigo=2 saida='FALHA arquivo monitorado autorreferente: coleta-disparos.log resolve para base, pendente, log ou dentro da trava derivada da base; esses destinos nunca entram em "arquivos"'
7 duplicado resolvido: codigo=2 saida='FALHA arquivo monitorado duplicado por caminhos diferentes: a.md e ./a.md resolvem para o mesmo arquivo'
8 superficies monitorado ok: codigo=2 saida='NOVIDADE novo item monitorado: arquivo:superficies.json | NOVIDADE item removido da lista: arquivo:b.md'
9 confirmar com superficies: codigo=0 saida='BASE_CONFIRMADA'
10 silencio final: codigo=0 saida='SEM_NOVIDADE'
11 fuso invalido com tzdata: codigo=2 saida='FALHA fuso aprovado inválido: Foo/Bar; nada foi coletado'
12 fuso valido sem tzdata: codigo=0 saida='SEM_NOVIDADE'
13 fuso sem forma IANA sem tzdata: codigo=2 saida='FALHA fuso aprovado inválido: Foo; nada foi coletado'
14 config dentro da trava: codigo=2 saida='FALHA destinos da coleta ilegíveis ou inválidos: destino da coleta dentro da trava derivada da base (/tmp/tmpgiws6sy4/estado-coleta.json.lock): /tmp/tmpgiws6sy4/estado-coleta.json.lock/coleta-config.json; log, superficies, config, base e pendente ficam fora da trava'
log: carimbo America/Sao_Paulo com -03:00 com tzdata; sem tzdata, fuso=America/Sao_Paulo-sem-tzdata sem deslocamento e código 0; nenhum código fora de 0/2
```

**Rodada da 11ª correção (2026-12-31, comando literal paramétrico com os cinco destinos
--superficies/--base/--raiz-estado/--log/--fuso executado como escrito no README, placeholders
substituídos por caminhos absolutos; restabelecimento com sucesso apaga o pendente antigo): 11
execuções locais registradas**, saída real do script:

```text
1. literal cinco parametros primeira coleta: codigo=2 saida='NOVIDADE novo item monitorado: arquivo:a.md\nNOVIDADE novo item monitorado: arquivo:b.md'
2. literal confirmar base: codigo=0 saida='BASE_CONFIRMADA'
3. literal silencio: codigo=0 saida='SEM_NOVIDADE'
4. mudanca gera pendente (fuso="não informado"): codigo=2 saida='NOVIDADE mudou: arquivo:a.md\nNOVIDADE mudou: arquivo:b.md'
5. restabelecer proprio com externa: codigo=2 saida='NOVIDADE mudou: arquivo:b.md\nNOVIDADE externa não absorvida pelo restabelecimento; reporte e confirme depois'
6. confirmar apos relatorio: codigo=0 saida='BASE_CONFIRMADA'
7. silencio final: codigo=0 saida='SEM_NOVIDADE'
8. mudanca propria gera pendente: codigo=2 saida='NOVIDADE mudou: arquivo:a.md'
9. restabelecer proprio limpa pendente antigo: codigo=0 saida='BASE_RESTABELECIDA' (pendente existia antes, nao existe depois)
10. silencio apos restabelecer: codigo=0 saida='SEM_NOVIDADE'
11. sem --fuso (quatro parametros, o defeito dos docs): codigo=2 saida='FALHA destinos da coleta ilegíveis ou inválidos: destinos da coleta incompletos, falta explícito: fuso; nenhum destino padrão silencioso é usado'
log silencioso: 11 linhas, carimbo no fuso aprovado ou sem deslocamento rotulado fuso=não-informado/sem-fuso; nenhum UTC inventado
```

**Rodada da 9ª correção (2026-12-31, ramo sem fuso governante: config fuso="não informado" literal,
log sem deslocamento, nunca UTC): 11 execuções locais registradas**, saída real do script:

```text
1. sentinel primeira coleta item novo: codigo=2 saida='NOVIDADE novo item monitorado: arquivo:a.md\nNOVIDADE novo item monitorado: arquivo:b.md'
2. sentinel repetida nao absorveu: codigo=2 saida='NOVIDADE novo item monitorado: arquivo:a.md\nNOVIDADE novo item monitorado: arquivo:b.md'
3. sentinel confirmar base provisoria: codigo=0 saida='BASE_CONFIRMADA'
4. sentinel silencio literal: codigo=0 saida='SEM_NOVIDADE'
5. sentinel mudanca detectada: codigo=2 saida='NOVIDADE mudou: arquivo:a.md'
6. sentinel restabelecer proprio: codigo=0 saida='BASE_RESTABELECIDA'
7. sentinel silencio apos restabelecer: codigo=0 saida='SEM_NOVIDADE'
8. fuso invalido parametro vence config: codigo=2 saida='FALHA fuso aprovado inválido: Nao/Existe; nada foi coletado'
9. config sem fuso: codigo=2 saida='FALHA destinos da coleta ilegíveis ou inválidos: destinos da coleta incompletos, falta explícito: fuso; nenhum destino padrão silencioso é usado'
10. fuso IANA valido silencio: codigo=0 saida='SEM_NOVIDADE'
11. argumento desconhecido loga sentinel: codigo=2 saida='FALHA destinos da coleta ilegíveis ou inválidos: argumento desconhecido: --desconhecido'
log silencioso: 11 linhas, 8 com fuso=não-informado e carimbo sem deslocamento, 1 fuso=Nao/Existe sem deslocamento, 1 fuso=sem-fuso sem deslocamento, 1 fuso=America/Sao_Paulo com -03:00; nenhum UTC nem +00:00 no log
```

**Rodada da 8ª correção (2026-12-31, script atual desta versão: segredo em query/fragmento rejeitado
e mascarado, config/superficies vazio/incompleto como FALHA, primeira execução fechando em
SEM_NOVIDADE literal): 15 execuções locais registradas**, saída real do script, token mascarado, log
bruto da rodada (2 disparos sem destino de log extraível — config vazio e nenhum parâmetro — não
geram linha de log, como declarado no script; os outros 13 geram):

```text
1. primeira coleta item novo: codigo=2 saida='NOVIDADE novo item monitorado: arquivo:a.md\nNOVIDADE novo item monitorado: arquivo:b.md'
2. coleta repetida nao absorveu: codigo=2 saida='NOVIDADE novo item monitorado: arquivo:a.md\nNOVIDADE novo item monitorado: arquivo:b.md'
3. confirmar base provisoria: codigo=0 saida='BASE_CONFIRMADA'
4. silencio literal: codigo=0 saida='SEM_NOVIDADE'
5. url auth rejeitada mascarada: codigo=2 saida='FALHA url não coletada https://exemplo.com/p?auth=*** — URL com parâmetro sensível na query/fragmento rejeitada; coleta é sem credencial\nNOVIDADE item removido da lista: arquivo:a.md\nNOVIDADE item removido da lista: arquivo:b.md'
6. url key rejeitada mascarada: codigo=2 saida='FALHA url não coletada https://exemplo.com/p?key=*** — URL com parâmetro sensível na query/fragmento rejeitada; coleta é sem credencial\nNOVIDADE item removido da lista: arquivo:a.md\nNOVIDADE item removido da lista: arquivo:b.md'
7. url fragmento access_token rejeitada mascarada: codigo=2 saida='FALHA url não coletada https://exemplo.com/p#access_token=*** — URL com parâmetro sensível na query/fragmento rejeitada; coleta é sem credencial\nNOVIDADE item removido da lista: arquivo:a.md\nNOVIDADE item removido da lista: arquivo:b.md'
8. superficies vazio: codigo=2 saida='FALHA superficies.json vazio: nenhuma superfície monitorada; silêncio seria falso'
9. superficies incompleto: codigo=2 saida='FALHA superficies.json incompleto, falta: urls'
10. config vazio: codigo=2 saida='FALHA destinos da coleta ilegíveis ou inválidos: destinos da coleta incompletos, falta explícito: base, fuso, log, raiz_estado, superficies; nenhum destino padrão silencioso é usado'
11. config sem fuso: codigo=2 saida='FALHA destinos da coleta ilegíveis ou inválidos: destinos da coleta incompletos, falta explícito: fuso; nenhum destino padrão silencioso é usado'
12. sem config nem parametros: codigo=2 saida='FALHA destinos da coleta ilegíveis ou inválidos: destinos da coleta incompletos, falta explícito: base, fuso, log, raiz_estado, superficies; nenhum destino padrão silencioso é usado'
13. mudanca externa apos restaurar superficies: codigo=2 saida='NOVIDADE mudou: arquivo:b.md'
14. confirmar apos relatorio: codigo=0 saida='BASE_CONFIRMADA'
15. silencio final literal: codigo=0 saida='SEM_NOVIDADE'
log silencioso: 13 linhas, nenhum segredo em base/pendente/log
```

**Rodada da 7ª correção (2026-12-31, base pendente/confirmação, restabelecimento só do próprio, log
de todo disparo, fuso, trava, token mascarado): 14 execuções locais registradas**, log bruto da
rodada:

```text
1. coleta item novo: codigo=2 saida='NOVIDADE novo item monitorado: arquivo:frentes/x/ESTADO.md\nNOVIDADE novo item monitorado: arquivo:outro.md'
2. coleta repetida nao absorveu: codigo=2 saida='NOVIDADE novo item monitorado: arquivo:frentes/x/ESTADO.md\nNOVIDADE novo item monitorado: arquivo:outro.md'
3. confirmar base: codigo=0 saida='BASE_CONFIRMADA'
4. silencio: codigo=0 saida='SEM_NOVIDADE'
5. mudanca externa: codigo=2 saida='NOVIDADE mudou: arquivo:outro.md'
6. restabelecer proprio com externa pendente: codigo=2 saida='NOVIDADE mudou: arquivo:outro.md\nNOVIDADE externa não absorvida pelo restabelecimento; reporte e confirme depois'
7. coleta externa continua: codigo=2 saida='NOVIDADE mudou: arquivo:outro.md'
8. confirmar apos relatorio: codigo=0 saida='BASE_CONFIRMADA'
9. silencio final: codigo=0 saida='SEM_NOVIDADE'
10. argumento desconhecido loga: codigo=2 saida='FALHA destinos da coleta ilegíveis ou inválidos: argumento desconhecido: --desconhecido'
11. fuso invalido: codigo=2 saida='FALHA fuso aprovado inválido: Nao/Existe; nada foi coletado'
12. url com token rejeitada mascarada: codigo=2 saida='FALHA url não coletada https://exemplo.com/p?token=*** URL com token/segredo na query, no fragmento ou no caminho (path) rejeitada; coleta é sem credencial\nNOVIDADE item removido da lista: arquivo:frentes/x/ESTADO.md\nNOVIDADE item removido da lista: arquivo:outro.md'
13. trava concorrente: codigo=2 saida='FALHA coleta concorrente: outra coleta está rodando (trava <tmp>/scripts/estado-coleta.json.lock); nada foi gravado'
14. proprio desconhecido: codigo=2 saida='FALHA item próprio não monitorado: arquivo:nada.md; nada foi absorvido'
log silencioso: 14 linhas, nenhuma com o token
```

**Rodada da 6ª correção (2026-12-31, script configurável por
parâmetro/config + log silencioso): 14 execuções locais registradas**,
nesta ordem, com código de saída — destinos corrigidos por parâmetro
(superficies/base/raiz fora do padrão, arquivo relativo resolvido
contra a raiz): item novo (2), silêncio (0), mudança detectada (2),
silêncio após mudança (0); destinos por `--config`: item novo (2),
silêncio (0); parâmetro vencendo config errada (0); argumento
desconhecido (2, FALHA); config com chave desconhecida (2, FALHA);
log em pasta inexistente (2, FALHA do log, sem silêncio falso); URL
com credencial embutida (2, rejeitada sem imprimir a credencial, saída
e log mascarados); `localhost` (2); JSON quebrado (2); linha de base
estruturalmente errada (2, base corrompida preservada sem
sobrescrever). O log silencioso gravou 10 linhas (uma por disparo com
`--log` válido, incluindo os códigos 0), nenhuma com a credencial.
Nenhum código fora de 0/2.

**Rodada da 5ª correção (2026-12-31, script inalterado desde `a300bea`
exceto docstring): 20 execuções locais registradas**, nesta ordem, com
código de saída — base provisória/item novo (2), silêncio (0), mudança
detectada (2), silêncio após mudança (0), JSON lista no topo (2),
`arquivos` como texto (2), item número (2), item `null` (2), chave
desconhecida (2), JSON quebrado (2), URL com credencial embutida (2,
rejeitada sem imprimir a credencial, saída mascarada
`https://***@...`), `localhost` (2), IP privado (2), loopback (2),
host `.local` (2), esquema não-http (2), arquivo ausente (2), linha de
base estruturalmente errada (2, base corrompida preservada sem
sobrescrever), nova base após remover a corrompida (2) e silêncio
final (0). Nenhum código fora de 0/2; toda leitura que não aconteceu
saiu `FALHA ...` código 2.

**Rodada anterior (4ª correção, `a300bea`): 19 execuções registradas**
— base provisória (código 2, item novo), silêncio (código 0), JSON com
lista no topo, `arquivos` como texto, item número, item `null`, chave
desconhecida, JSON quebrado, URL com credencial embutida (rejeitada
sem imprimir a credencial), `localhost`, IP privado, loopback, host
`.local`, esquema não-http, arquivo ausente, linha de base
estruturalmente errada (rejeitada sem sobrescrever), nova base depois
de removida a corrompida, mudança detectada e silêncio depois dela.
Todos saíram só com código 0 ou 2, com `FALHA ...` em toda leitura que
não aconteceu. Três checagens unitárias adicionais nessa rodada:
redirecionamento para host privado rejeitado pela validação de cada
salto, máscara de URL com credencial sem expor a senha, e a chave de
exemplo do outbox recalculada a partir da serialização exata
conferindo com o valor publicado no método.

## Collection script tests

The counts below are **distinct, labeled rounds** — they do not add up
and do not contradict each other: each round exercised the script
version of its fix, with its own case set.

**26th-fix round (2026-12-31, enumerated in the real form: credentials by inverted composition —
separators outside the list `# @ ! , ; % ? * & $ ^ | ( ) [ ] { } < >` in a filename (20), an
extension before the secret, a secret in the middle with a known extension, a short secret as the
final extension, an unknown extension, `secret.md.`, `api-key#`, a path component, and the file key
(8), valueless `password.txt`/`secret.md` and `author.nota.txt` preserved, declared overmasking, and
a distinct key by hash (5); a space in loose text the same as a key — `password <phrase>`,
`secret.txt <phrase>`, `api-key`, `token`, a lone name with the value on the next line, a lone name
with extension, and a homoglyph (7), `author Maria` preserved and a quoted item not overmasking
`detail=` (2); Σ and the complete table — initial Σ, Σ in the middle, lunate sigma, eta, beta,
Cyrillic ve/ka, and Σ in a filename (8); XML with a colon in any position — initial, two colons,
attribute, namespaced attribute, unclosed, an ordinary tag preserved, and URL rejection (7); a
sensitive name longer than 80 characters in text and quoted (4); a URL with a separator outside the
list — fragment/query after `password` masking and rejecting, a `#` component, and `author`
preserved (5); the `dir_fd`/Windows limit — unsupported exits with a declared FAILURE and supported
passes (2); the docstring with the final-baseline no-writing branch (1); a real subprocess flow with
a `password#<secret>.txt` file collecting, confirming, a masked baseline with hash, pending file,
own-item re-establishment, and a log with no secret (6); URL `--proprio` on a local server —
collection, confirmation, news, and re-establishment of the own URL (4): 79/79 recorded local
tests**, output checked by the executor, plus the 25th-round regression 52/52; the round's PT+EN
mechanical sweep: 0 errors (PT edges 4/4 byte-identical by hash, EXECUTANDO outbox 3/3 identical to
OUTBOX, invite once only in each README footer). No cold retest by the executor and no final ready.

**25th-fix round (2026-12-31, enumerated in the real form: credentials — uppercase homoglyphs in
text, URL, and filename and uppercase Greek (9), XML namespaces in tags, a sensitive prefix,
attributes on ordinary and namespaced tags, unclosed, and URL rejection (8),
`password.<secret>`/`secret.<secret>`/path-component/`api.key.` files with `password.txt` and
`author.nota.txt` preserved, URL masking and rejection, and a hash-distinct key (8), value after one
and after several blank lines, the first-non-empty-only limit, and the following line with a value
preserved (4); pending file with complete keys and rejection without `atual`, without `removidos`,
and with an extra key (4); docstring reason codes 51 named + `unexpected_error` = 52 (1); case proof
running under simulated darwin and win32 (2); invented name without tzdata labelled as the limit
(1); lock acquired through a temporary folder and no-replace rename, renewal on a swapped path
failing with no effect on the victim, release not removing the victim, occupied acquisition with no
effect, and pending removal without the lock refused (5); slow-redirect URL as a deadline FAILURE
within the limit and a fast redirect ok on a local server (2); the exchange window with the
temporary file holding the old content (1); the real subprocess flow with a `password.<secret>` file
collecting, confirming, a masked baseline with hash, a pending file created and removed on restore
under the lock, and a secret-free log (6): 52/52 local tests recorded**, output checked by the
executor; the round's PT+EN mechanical sweep: 0 errors. No cold retest by the executor and no final
ready.

**24th-fix round (2026-12-31, enumerated in the real form: credentials — HTML entity in an unquoted
name in text and URL pairs, named/escape/fullwidth separators, XML content/attribute/unclosed,
next-line unindented value, leetspeak and homoglyph, secret-bearing filename,
author/monkey/passaporte and next-line-with-value preservation, entity/XML/leetspeak URL rejection,
and a stable distinct hash-masked file key (25); parent/race — prohibited parent not created in
writes or log, legitimate new parent, existing-target swap preserving mode, hardlink on the same
inode, legitimate log, simulated non-Linux fail-closed containment without /proc, counted bounded
scandir, lock acquired/released, and lost ownership writing no baseline (12); real subprocess flow
with a monitored secret-bearing filename — collection, confirmation, baseline/log with no secret and
a hash-masked key, silence, own-item restore, and an expired dispatch deadline (8): 45/45 recorded
local tests**, output checked by the executor; PT+EN mechanical sweep (identical outbox canon 6/6
with reservation/token/version recheck before rename and after a 15-minute resume, DST and 48 slug
in governing files/method/templates, partial path code span 0, invite once only in each README
footer and 0 in the evidence, A1–A11+B1–B18 block in both READMEs, reason 52, sanitization with no
e-mail/CPF, PT/EN semantic parity of the round's terms): 0 errors. No cold retest by the executor
and no final ready: a separate auditor and a new cold agent come next.

**23rd-fix round (2026-12-31, enumerated in the real form: credentials — accented Unicode name whole
phrase, JSON with unicode escape in the name, JSON key with space inside the quotes, double-percent
separator, short Basic, loose lowercase Basic user:password, passphrase/pass/secretkey in text and
URL rejecting and masking, access_token=/secret= whole phrase, author/monkey preserved; log/write
parent — FIFO parent without hanging, parent symlink into the lock creating no file, parent renamed
into the lock detected by pinned-fd identity, write with parent symlink into the lock and
nonexistent target creating nothing, normal/symlink/hardlink writes, 0 write as declared FAILURE;
huge — 10,000 limit before enumerating log protected files, case duplicate in a folder with no proof
detected without pairwise comparison, deadline covering file signing; code minors — fresh owner with
old directory mtime is not a stale lock, failed pending removal declared without SEM_NOVIDADE;
end-to-end collection NOVIDADE code 2 → BASE_CONFIRMADA code 0 → SEM_NOVIDADE code 0 with log lines
for all three): 40/40 executor cases in the real form + PT+EN rendering sweep (orphan table row,
escape outside code span in a cell, command in code span) with no error besides the placeholder-name
mention in the guide closed list. No cold retest by the executor and no final ready: a separate
auditor and a new cold agent come next.**

**22nd-fix round (2026-12-31, enumerated in the real form: credentials — WWW-Authenticate Digest,
Proxy-Authenticate Basic, JSON password, JSON Authorization Basic, single-quoted password, password=
phrase, indented folded header, percent Authorization, percent password=, fully percent-encoded with
%3D, %3A, authenticate, authentication JSON, senha= phrase, Cookie, bare Basic, author/monkey and
basic prose preserved (18); log — parent symlink into the lock refused without creating a file
inside it and short write completing the line (2); huge surfaces — 10,000 limit refusing 10,001 and
accepting 10,000, linear duplicates over 3,000 files, hardlink duplicate, expired total deadline for
file+URL (5); relative config through a symlink resolving in the real folder (1); lock with future
mtime alive as lock_held, never stolen (1); outbox simulated on disk — provisional key derived from
the token as 64 hex, provisional seven-line owner with versao_esperada=0, multiple abandoned
reservations in oldest-to-newest order, lock that came back alive restored (4); slug ß/ø/ł
transliterated and symbol fallback (2); reason enumerated 52=52 (1); rendering sweep of
cells/angles/commands (1); reservation-source canon identical PT 6/6 and EN (2): 37/37 local tests
recorded**, output checked by the executor; PT+EN mechanical sweep (identical edges in the 4 files,
placeholders 66 = guide list, invite once in each README footer, sanitization with no e-mail/CPF,
cells with no unescaped pipe, `automacao-<posição>` in code span, index command in a fenced block):
0 errors. No cold retest by the executor and no final ready: a separate auditor and a new cold agent
come next.

**21st-fix round (2026-12-31, enumerated in the real form: credentials — Digest/Hawk/AWS4 with
name=value parameters, Proxy-Authorization, Cookie, Set-Cookie, X-Api-Key, WWW-Authenticate,
password: and senha: whole phrase, loose Digest, Authorization=, author/monkey preserved and next
line preserved (15); log — check→open race with a planted hardlink refused with no line in the
protected file, dangling symlink with a hardlink target refused likewise, legitimate log writing
(5); FIFO — JSON/signature/log/owner possession/renewal never blocking and refusing, release with a
FIFO owner removing nothing (9); initial owner — exists with token, hardlink planted in the
acquisition race failing without truncating the protected file and with no token, renewing a
hardlink-swapped owner refused, releasing a swapped owner removing nothing, releasing one's own
removing it (8); atomic write — symlink to a protected file and into the lock refused untouched,
legitimate symlink writing the target (5); double crash simulated on disk — current lock in trava/,
abandoned reservation in reserva-anterior/, own new lock, third recoverer with the named path
reserva-anterior/reserva-anterior/trava/ and the second's lock preserved, seven-line owner in order
(6); plus the whole 20th-fix round re-run as regression (71/71): 50/50 recorded local tests**,
output checked by the executor; cold retest and separate audit pending, no final ready.

**20th-fix round (2026-12-31, enumerated: credentials — oauth2 segment/key/URL mask/text/oauth2=
(5), nested JWT in next/redirect/state/return_to/x rejected and masked (10), JWT in fragment,
encoded fragment and double encoding (3), Authorization Basic/Token/Bearer/Digest/Negotiate/no
scheme and quoted Bearer and loose Token masking the value (9), %6f%61uth in
path/key/text/%6f%61uth= and oauth%32 decoded before checking (5),
senha/senhas/clave/contraseña/contrasena/passwort/parola/palavra-passe/mot-de-passe as = and key
(18), senha in path, author and monkey not sensitive (3); Unicode — NFC≠NFD, same NFC/NFD
destination nonexistent and existing, NFD containment in an NFC folder, legitimate outside,
duplicated NFC/NFD surfaces, NFD log × NFC monitored file (7); lock/log/write — owner with token,
renewing one's own, renewing someone else's refused with their owner intact, someone else's lock not
removed on release (5), log through a symlink writing the target with the link preserved and 20
whole lines without interleaving (3), atomic write preserving symlink and hardlink on the same inode
(2), own-only restore failing with own_not_absorbed and no external_not_absorbed (1): 71/71 recorded
local tests**, output checked by the executor; cold retest and separate audit pending, no final
ready.

**19th-fix round (2026-12-31, enumerated like the previous rounds: narrow case proof — lone straße
with no proof and nonexistent A/a same destination, ﬀ ligature with no proof, İ/ı/K with no proof (3
tests), broken symlink Link.md on a real FS distinguishing via absent swapped lstat and simulated
casefold with no proof, ASCII a.md proving distinction with A.md distinct from the protected file
and simulated casefold A.md=a.md same destination, `_dentro` legitimate sibling with a
distinguishing parent false-positive removed (2 tests), exact containment, empty folder with no
proof fail-closed; oauth/Bearer — sensitive segment, masking in URL and text, Authorization: Bearer
and bare Bearer masking the value, oauth key sensitive; mode — exclusive modes `mode=invalid` in the
parser and in the log via CLI code 2, normal confirm; hardlink — monitored hardlink to dono.txt
self-reference, baseline/log hardlink same destination (2 tests); executor with no short-circuit —
existing protected file with ASCII proof distinct, digits-only folder with no proof same
destination; SEM_NOVIDADE/0 regression; log A.md not corrupting protected a.md): 31 recorded local
tests, all OK, no code outside 0/2 in script runs. New PT+EN mechanical sweep (table cells vs
header, `<...>` outside code spans outside the prompt block, identical enumerations — five cases,
technical list 111/111 in 18 occurrences, automation table in step 4/6/edges/PT/EN FAQ with
pre-existing slug, identical PT edges, outbox/order canon, EN tokens × script, invite 1× in the
footer, placeholders 66 = guide list, sanitization): 0 errors.**

**18th-fix round (2026-12-31, case fail-closed: a real case-sensitive folder proves it from a
lettered internal entry and keeps a case-swapped nonexistent destination distinct, coexisting
A.md/a.md distinct, an empty digits-only folder indeterminable with a nonexistent destination
differing only in case counting as the same destination, the real root with lettered entries proving
distinction, a declared simulated case-insensitive folder with no proof, lock containment differing
only in case in an empty folder, a log differing only in case from a nonexistent monitored file in
an empty folder rejected without creating a file; auth as a strong name: `/auth/<value>` and
`/authorization/<value>` sensitive, `/code/<value>` and `/author/<value>` not, masking in URL and
loose text without leaking the value; R2: log with no --superficies/--base/--raiz-estado, with no
superficies/root, a relative item with no root, and an incomplete config with no
base/superficies/root, all code 2 with `log_protected_unenumerable` and no line written; outbox:
exclusive-creation reservation failing on the second attempt and the lock renamed inside the
reservation with a readable owner, simulated; silence SEM_NOVIDADE/0 regression): 23 recorded local
tests, all OK, no code outside 0/2 in script runs. New mechanical sweep (table cells vs header,
`<...>` outside code spans by paragraph, identical enumerations — five cases, technical list
111/111, automation table in step 4/6/edges/PT/EN FAQ, identical PT edges —, invite 1× in the
footer, placeholders 66 = guide list, sanitization): 0 errors.**

**17th-fix round (2026-12-31, log validated before any effect: log=monitored file in collection and
confirmation writing no pending/baseline with monitored/baseline/pending intact, unreadable
superficies with no pending file and no log line; duplicate key in baseline and pending file with a
normal log line and files intact, duplicate in superficies with no line; mode= from the parser with
--proprio=--confirmar-base in restore recording mode=restore, never mode=confirm; case: a
case-sensitive folder keeps A.md/a.md distinct and, with a simulated case-insensitive folder, a
not-yet-existing destination differing only in case counts as the protected file; silence
SEM_NOVIDADE and ambiguity-no-line regressions): 12 recorded local tests, all OK. Extended PT+EN
mechanical sweep (five-case enumeration identical where cited PT/EN; zero explanatory double-brace
literal outside a real placeholder; presumed tone/single attribution in IDENTITY; unconditional
"nenhuma adicional/no additional exception" PT/EN; escaping with the backslash form; broken sentence
with lowercase after a period; case including Linux in PT/EN edges): 0 errors.**

**16th-fix round (2026-12-31, invocation-ambiguity fail-closed: every repeated parameter —
superficies, base, raiz-estado, log in both orders, fuso, config, flag, equals form —, every
duplicate config key — superficies, base, raiz_estado, log, fuso, unknown —, config+parameter
combinations, unknown argument, positional, and missing value, always with the log pointing at the
second occurrence's protected file: no line written to any destination, protected file intact,
output with FALHA reason=log_protected_unenumerable together with the original failure; --log
without a value never falls back to the config log; invalid timezone with = and with quotes/line
break escaped as %XX in the log's tz= label; pending-write failure in confirmation and restore with
FALHA reason=pending_write_failed on output): 30 recorded local tests, all OK. Updated adversarial
mechanical sweep (template placeholders extracted under every grammar = the guide's closed list, 66
= 66 in both directions; unconditional "no additional/none declared" across line breaks;
backup-before-tables order in the PT/EN prompt, guide, and method; nested placeholder; IDENTITY
residue): 0 errors.**

**15th-fix round (2026-12-31, protection composition: unreadable superficies in the auditor's 4
variants — broken JSON, FIFO, over 10,000,000 bytes, "arquivos" not a list/non-text item — with a
log symlink to a monitored file neither corrupting it nor writing a line (FALHA
reason=log_protected_unenumerable); log symlinks to
pending/script/config/superficies/baseline/monitored file and log=owner inside the lock rejected
intact; log hardlink to a monitored file rejected and a case alias on a case-sensitive system
treated as a distinct file; incomplete/empty config with parameters completing it = FALHA
incomplete_destinations; baseline/superficies/log/config pointing at the script itself by path,
symlink, and hardlink = FALHA with the script intact; `--proprio '--confirmar-base=<value>'`
accepted in the space form and exact '--confirmar-base' = missing_value; reverted news confirmed
with no extra confirmation (SEM_NOVIDADE, pending removed); proxy proved by intercepting the built
opener with ProxyHandler({}) and empty proxies, no network; lock released joining the heartbeat
thread, owner file does not resurrect): 35 recorded local tests, all OK, no code other than 0/2 in
script runs.**

**14th-fix round (2026-12-31, script edges: --proprio '--algo' in the mandated quoted form and a
reserved item in the equals form, log symlink/hardlink to surfaces/config/monitored file/baseline
without corrupting, log/monitored/surfaces FIFO without hanging, huge monitored file, duplicate and
self-reference via hardlink, baseline symlink/hardlink breaking neither link nor inode, dangling
pending symlink, environment proxy ignored with a path token rejected masked): 36 recorded local
runs** — initial collection/confirm/silence (2/0/0), --algo item new/confirm (2/0), quoted --proprio
'--algo' restore (0 BASE_RESTABELECIDA) and silence (0), reserved-name item new/confirm (2/0),
--proprio=--confirmar-base restore (0), space form with a reserved token (2 reason=missing_value),
restore surfaces/confirm (2/0), log symlink to surfaces/config/monitored/baseline (2
reason=log_self_referential each, target byte-identical), log hardlink to a monitored file (2,
untouched), log FIFO (2 reason=log_write_failed, no hang), monitored FIFO (2
reason=not_regular_file), huge monitored file (2 reason=file_too_large), duplicate via hardlink (2
reason=duplicate_resolved_item), monitored hardlink to the baseline (2
reason=self_referential_item), baseline symlink collect/confirm (2/0, link preserved, target
updated), baseline hardlink collect/confirm (2/0, other name sees the new baseline), dangling
pending symlink collect/confirm (2/0, link preserved, target created), surfaces FIFO (2
reason=not_regular_file, no hang), proxy environment ignored with path token rejected masked (2
reason=url_sensitive_parameter), final restore/confirm/silence (2/0/0). No code other than 0/2, no
stderr. The raw PT log above is the round's record.

**13th-fix round (2026-12-31, field-by-field schedule truth in the docs; script with neutral
output/log tokens, path token rejected and masked without fetching, symlink self-reference via
realpath, repeated parameter/duplicate JSON key as FALHA, slashless IANA timezone without tzdata,
confirm with no pending file under a closed return, and the literal command with quoting executed in
a POSIX shell with a path containing space, single and double quotes, $, ;, and a line break,
including `--proprio` with a line break): 32 recorded local runs** — initial collection (2 NOVIDADE
reason=new_item), confirm (0 BASE_CONFIRMADA), silence (0 SEM_NOVIDADE), confirm with no pending
file and no news (0 SEM_NOVIDADE), confirm with no pending file and news (2 FALHA
reason=confirm_no_pending), changed/confirm (2/0), repeated parameter and repeated flag (2
reason=repeated_parameter), --parameter=value form (0), missing value (2 reason=missing_value), five
path-token URLs rejected masked with the secret absent from output, log, and pending file (2
reason=url_sensitive_parameter), restore/confirm (0/0), monitored symlink to base (2
reason=self_referential_item), duplicate via symlink (2 reason=duplicate_resolved_item), log symlink
to base and coincident destinations via symlink (2
reason=log_self_referential/coincident_destinations, base untouched),
EST5EDT/UTC/Factory/America/Sao_Paulo without tzdata (0, `tz=<zone>-no-tzdata` in the log) and Foo
without tzdata (2 reason=invalid_timezone), duplicate config key (2 reason=duplicate_json_key), and
the quoted literal command collecting/confirming/restoring the own item with a line break/silence
(2/0/0 BASE_RESTABELECIDA/0, tz=not-informed, mode=restore in the log, no injected command
executed). No code other than 0/2, no stderr.

**12th-fix round (2026-12-31, derived destinations/self-reference/no-tzdata: log equal to the
derived pending file, monitored file equal to base/log, resolved duplicate, config inside the lock,
valid timezone without tzdata simulated with a nonexistent PYTHONTZPATH): 14 recorded local runs** —
initial collection (2), confirm baseline (0), silence (0), log equal to the derived pending file as
self-referential-log FALHA (2, nothing written there), monitored base and monitored log as
self-referential FALHA (2 each), resolved duplicate a.md/./a.md (2), superficies.json itself
monitored as new item (2), confirm (0), final silence (0), invalid timezone with tzdata present (2),
valid timezone without tzdata closing on SEM_NOVIDADE (0, log stamped
fuso=America/Sao_Paulo-sem-tzdata with no offset), non-IANA-shaped timezone without tzdata (2),
config inside the lock (2). No code other than 0/2. The raw PT log above is the round's record.

**11th-fix round (2026-12-31, the literal parametric command with the five destinations
--superficies/--base/--raiz-estado/--log/--fuso executed as written in the README, placeholders
replaced by absolute paths; a successful re-establishment deletes the old pending file): 11 recorded
local runs** — literal five-parameter first collection (2), confirm baseline (0 BASE_CONFIRMADA),
silence (0 SEM_NOVIDADE), change generating the pending file under fuso="não informado" (2),
re-establish own item with an external change pending (2, external not absorbed), confirm after the
report (0), final silence (0), own change generating the pending file (2), re-establish own item
clearing the old pending file (0 BASE_RESTABELECIDA, pending file present before and absent after),
silence after re-establishing (0), and the four-parameter command without --fuso — the docs defect —
as FALHA code 2 naming the missing fuso. The silent log wrote 11 lines, stamped in the approved
timezone or with no offset labeled fuso=não-informado/sem-fuso; no invented UTC. No code other than
0/2.

**9th-fix round (2026-12-31, no-governing-timezone branch: config fuso="não informado" literal,
no-offset log, never UTC): 11 recorded local runs** — sentinel first collection new item (2),
sentinel repeat not absorbing (2), sentinel confirm provisional baseline (0 BASE_CONFIRMADA),
sentinel literal silence (0 SEM_NOVIDADE), sentinel change detected (2), sentinel own-item
re-establishment (0 BASE_RESTABELECIDA), sentinel silence after re-establishment (0), invalid
timezone parameter beating config (2 FALHA), config without timezone (2), valid IANA timezone
silence (0), unknown argument logging the sentinel (2); silent log wrote 11 lines, 8 labeled
fuso=não-informado with a no-offset stamp, 1 fuso=Nao/Existe with no offset, 1 fuso=sem-fuso with no
offset, 1 fuso=America/Sao_Paulo with -03:00, and no UTC or +00:00 anywhere in the log. The raw PT
log above is the round's record.

**8th-fix round (2026-12-31, this version's current script: query/fragment secrets rejected and
masked, empty/incomplete config/superficies as FALHA, first run closing on literal SEM_NOVIDADE): 15
recorded local runs** — first collection new item (2), repeated collection not absorbing (2),
confirm provisional baseline (0 BASE_CONFIRMADA), literal silence (0 SEM_NOVIDADE),
auth/key/fragment-token URLs rejected masked (2 each, no secret in baseline/pending/log), empty
superficies (2), incomplete superficies (2), empty config (2), config without timezone (2), no
config or parameters (2), external change (2), confirm after report (0), final literal silence (0);
silent log wrote 13 lines (the empty-config and no-parameter dispatches have no extractable log
destination, as declared in the script). The raw PT log above is the round's record, with the real
output of the current script and masked tokens.

**7th-fix round (2026-12-31, pending baseline/confirmation, own-item-only re-establishment,
every-dispatch log, timezone, lock, masked token): 14 recorded local runs** — new item (2), repeated
collection not absorbing (2), confirm (0 BASE_CONFIRMADA), silence (0), external change (2),
own-item re-establishment with external news pending (2, external not absorbed), external news
persists (2), confirm after report (0), final silence (0), unknown argument logged (2), invalid
timezone (2), token URL rejected masked (2), concurrent lock (2), unknown own item (2); silent log
wrote 14 lines, none containing the token. The raw PT log above is the round's record.

**6th-fix round (2026-12-31, script configurable by parameter/config +
silent log): 14 recorded local runs**, in this order, with exit codes —
corrected destinations by parameter (superficies/base/root outside the
defaults, relative file resolved against the root): new item (2),
silence (0), detected change (2), silence after the change (0);
destinations by `--config`: new item (2), silence (0); a parameter
beating a wrong config (0); unknown argument (2, FALHA); config with
an unknown key (2, FALHA); log in a nonexistent folder (2, log FALHA,
no false silence); credential-bearing URL (2, rejected without
printing the credential, output and log masked); `localhost` (2);
broken JSON (2); structurally wrong baseline (2, corrupt baseline
preserved, not overwritten). The silent log wrote 10 lines (one per
dispatch with a valid `--log`, including the code-0 runs), none
containing the credential. No code other than 0/2.

**5th-fix round (2026-12-31, script unchanged since `a300bea` except
the docstring): 20 recorded local runs**, in this order, with exit
codes — provisional baseline/new item (2), silence (0), detected
change (2), silence after the change (0), top-level JSON list (2),
`arquivos` as text (2), numeric item (2), `null` item (2), unknown
key (2), broken JSON (2), credential-bearing URL (2, rejected without
printing the credential, masked output `https://***@...`),
`localhost` (2), private IP (2), loopback (2), `.local` host (2),
non-http scheme (2), missing file (2), structurally wrong baseline
(2, corrupt baseline preserved, not overwritten), fresh baseline
after removing the corrupt one (2), and final silence (0). No code
other than 0/2; every read that did not happen exited `FALHA ...`
code 2.

**Earlier round (4th fix, `a300bea`): 19 recorded runs** — provisional
baseline (code 2, new item), silence (code 0), top-level JSON list,
`arquivos` as text, numeric item, `null` item, unknown key, broken
JSON, credential-bearing URL (rejected without printing the
credential), `localhost`, private IP, loopback, `.local` host,
non-http scheme, missing file, structurally wrong baseline (rejected,
not overwritten), fresh baseline after removing the corrupt one,
detected change, and silence after it. Every run exited only 0 or 2,
with `FALHA ...` on every read that did not happen. Three additional
unit checks in that round: a redirect to a private host rejected by
per-hop validation, credential-URL masking without exposing the
password, and the outbox example key recomputed from the exact
serialization matching the value published in the method.

## O que esta evidência não prova

- Não há medição pública de tempo de instalação nem de resultado em
  instalações de terceiros; os tempos citados no README são estimativa
  do autor, declarada como estimativa.
- Teste por agente frio avalia o **desenho** (o procedimento escrito
  cumpre a promessa sem ambiguidade), não garante comportamento de
  nenhum modelo específico em nenhuma instalação específica.
- A versão de 2027-01-01 não tem reteste frio executável aprovado: o
  reteste foi bloqueado três vezes pelo sistema de segurança e a
  publicação foi decisão registrada do autor com a exceção acima. A
  leitura fria parcial e a execução do script pelo executor não
  provam a instalação por agente frio.
- O título "Antes o Muse concordava com você. Agora ele fala a
  verdade." é a promessa de desenho do sistema, não garantia absoluta —
  os limites honestos estão no README.

## What this evidence does not prove

- There is no public measurement of install time or third-party
  install outcomes; the times cited in the README are the author's
  estimate, declared as an estimate.
- Cold-agent testing judges the **design** (the written procedure
  fulfills the promise unambiguously), not the behavior of any specific
  model in any specific install.
- The 2027-01-01 version has no approved executable cold-agent
  retest: the retest was blocked three times by the safety system and
  publication was the author's recorded decision with the exception
  above. The partial cold reading and the executor's script run do not
  prove installation by a cold agent.
- The title "Before, Muse agreed with you. Now it tells the truth." is
  the system's design promise, not an absolute guarantee — the honest
  limits are in the README.

---

<sub>Parte do [MusiMax](https://github.com/GabrielBranquinho/musimax) — ambiente primeiro, automação
depois. / Part of [MusiMax](https://github.com/GabrielBranquinho/musimax) — environment first,
automation later.</sub>
