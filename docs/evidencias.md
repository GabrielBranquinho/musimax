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

**Lista única de exceções técnicas (critério único do idioma, a mesma no cabeçalho do prompt PT/EN, nos arquivos do passo 1 e no auditor):** `SOUL.md`, `IDENTITY.md`, `MEMORY.md`, `AGENTS.md`, `ESTADO-FRENTE.md`, `OUTBOX.md`, `INDICE-ESTADO.md`, `metodo-operacional.md`, `agente-de-especificacao.md`, `como-funciona-junto.md`, `instalacao-e-primeira-semana.md`, `evidencias.md`, `musimax-estado/`, `INDICE.md`, `frentes/<slug>/ESTADO.md`, `metodo/`, `coerencia/ROTEIRO.md`, `auditorias/`, `evidencias/`, `outbox.md`, `superficies.json`, `scripts/coleta_estado.py`, `scripts/coleta-config.json`, `estado-coleta.json`, `estado-coleta.json.pendente.json`, `estado-coleta.json.lock/`, `coleta-disparos.log`, `INVENTARIO.md`, `automacoes/<slug>/CONFIG.md`, `outbox.lock/`, `outbox.lock.recuperacao-<data-hora>-<executor>/`, `musimax-metodo/`, `musimax-auditorias/`, `musimax-evidencias/`, `musimax-dados-aprovados.md`, `backup-antes-do-musimax-AAAA-MM-DD/`, `rotina-monitoramento.md`, `coerencia/rotina-auditoria-mensal.md`, `evidencias-teste/arquivo-teste-executor.md`, `dono.txt`, `frente-1/frente-2`, `instalacao-musimax`, `automacao-<posição>`, `"arquivos"`, `"urls"`, `musimax-monitoramento-diario`, `musimax-auditoria-coerencia-mensal`, `musimax-coleta-diaria`, `musimax-automacao-<slug>`, `musimax-vigia-<slug>`, `trabalho`, `formacao`, `objetivos`, `projetos`, `como-aprende`, `estudos`, `financas`, `familia-saude-valores`, `equipamentos`, `conteudo-publico`, `automacoes`, `superficies`, `base`, `raiz_estado`, `log`, `fuso`, `--superficies`, `--base`, `--raiz-estado`, `--log`, `--fuso`, `--config`, `--confirmar-base`, `--restabelecer`, `--proprio`, `SEM_NOVIDADE`, `NOVIDADE`, `FALHA`, `BASE_CONFIRMADA`, `BASE_RESTABELECIDA`, `reason=`, `item=`, `detail=`, `tz=`, `mode=`, `exit=`, `output=`, `file:`, `url:` e os valores de `reason=` do script, `PENDENTE`, `EXECUTANDO`, `CONFIRMADO`, `INCERTO`, `acao`, `alvo`, `conteudo_sha256`, `discriminador`, `frente`, `"não informado"` — mais os nomes de placeholder entre chaves duplas e a docstring bilíngue do script. Fora dessa lista, de dado citado da pessoa e de nome próprio/URL, português restante em instalação em outro idioma é defeito; item da lista traduzido ou apagado também é defeito. / **Single technical-exceptions list (the single language criterion, the same in the PT/EN prompt header, in the step-1 files, and in the auditor):** the item-by-item list above, plus double-brace placeholder names and the script's bilingual docstring.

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
| 2026-12-31 | commit `53d9ab9` (8ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **3 grupos de gafe** — (1) fuso não informado sem ramo fechado em config/script/base/passo 4g/passo 6.5/auditor, com risco de UTC inventado ou FALHA permanente e mecanismo (c) sem destino executável nem pendência coerente em todo lugar; (2) aprovação só de B sem destino de registro fechado, sem deixar claro que nenhum template/mecanismo/exceção/tabela de A é instalado e quais arquivos são escrevíveis; (3) idioma corrigido no caminho PT sem lista de exceções técnicas item a item no prompt PT e nos arquivos do passo 1, auditor sem critério único, e demo EN com a fórmula de superficies.json incompleta. |
| 2026-12-31 | commit `62128a1` (9ª correção estrutural, sobre `53d9ab9`) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **3 grupos de gafe** — (1) aprovação só A / A+B parcial sem mapa determinístico dos arquivos governantes: branco de item B não aprovado podia ser aplicado (adicional/pasta/nome inventados ou declarados ausentes, seção apagada) sem seção pendente nomeada nem variante do auditor com zero placeholder; (2) idioma corrigido com frase de parada sem equivalente aprovável dentro dos 2 comandos (texto exato gerado sem aprovação ou pergunta extra) e, no EN, idioma da resposta desconhecido sem ramo fechado no A3/A5; (3) lista técnica sem crases/código em superfícies renderizadas (evidências e manual EN), com `<slug>` e afins invisíveis na renderização do GitHub, e sem ressalva nomeada para Python/shell ausente. Correções que essa versão tinha aplicado aos 3 grupos anteriores: ramo sem fuso governante com config fuso="não informado" literal aceito pelo script (coleta/base provisória/base final/teste de silêncio executáveis, log sem deslocamento, nunca UTC nem FALHA permanente, rotinas pendentes de fuso declaradas); ramo sem A aprovado com único arquivo escrevível ~/workspace/musimax-dados-aprovados.md e nenhum template/mecanismo/exceção/tabela/fusão instalado; lista única de exceções técnicas item a item no prompt PT e EN, nos arquivos do passo 1 e no critério único do auditor, e demo PT/EN com a fórmula completa de superficies.json. Mantidos 2 comandos, bloco de 29 itens, formato viral, sanitização, sem gasto, sem reescrever histórico, ZIP com 16 arquivos de texto sem social-preview.png e convite único no rodapé de cada README. **Versão amarrada ao commit:** o hash exato é o HEAD de `main` que contém esta página, lido no repositório, filho direto do commit reprovado `53d9ab9`; commit posterior que só atualize esta página (só-evidência) não muda a versão testada, que continua o commit imediatamente anterior, citado pelo hash no registro do reteste — verificável no histórico público. **Reteste por agente frio independente pendente** — nenhum resultado é afirmado antes dele, e o executor não fez reteste. |
| 2026-12-31 | commit `861c6d2` (10ª correção estrutural, sobre `62128a1`) | executor + varredura mecânica de renderização/duplicação/contradição | Correções aplicadas aos 3 grupos acima: mapa determinístico só A / A+B parcial nos arquivos governantes (item B aprovado em branco usa o destino de branco; item B não aprovado nunca usa branco nem valor presumido, fica seção pendente nomeada por item, sem adicional/pasta/nome inventados e sem seção apagada; auditor com variante pendente e zero placeholder também nas seções pendentes); idioma corrigido com regra aprovável da frase de parada dentro dos 2 comandos (frase exata da pessoa, equivalente literal aprovado pela regra do A3, ou seção pendente nomeada sem equivalente inequívoco; sem texto exato sem aprovação e sem pergunta extra) e EN com ramo fechado para idioma da resposta desconhecido (inglês do prompt e `STOP EVERYTHING` governam sem correção expressa); lista técnica única com crases/código item a item em todas as superfícies (prompt, arquivos do passo 1, evidências, manual PT/EN e critério do auditor, lista idêntica), `<slug>` e afins visíveis na renderização, e ramo sem Python/shell nomeado (script/config instalados, coleta/base/silêncio não executados nem alegados, pendência nomeada, auditor sem reprovar pela execução ausente). **Reteste por agente frio independente pendente** — o executor não retestou a própria correção. **Reprovou no reteste frio:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **3 grupos de gafe** — (1) comando exato paramétrico sem `--fuso` em A7/A8/passo 5/B16/6.5/manual dos READMEs PT/EN (quatro destinos enumerados onde o script exige cinco); (2) método operacional dizendo criar instrução `rotina-*.md` sem fuso informado e, na frase seguinte, não criar sem fuso governante; (3) esta página sem amarração citável da versão atual (linha da 10ª sem hash e sem procedimento verificável de commit só-evidência). Menores: frase truncada no como-funciona-junto, tabela manual EN do B15 incompleta para contas em branco com outro subcampo, A1 EN sem a frase de colisão com exceção/pasta do PT, e script sem declarar o limite de DNS rebinding na checagem de host nem limpar o pendente antigo no restabelecimento com sucesso. |
| 2026-12-31 | commit `37ced41` (11ª correção estrutural, sobre `861c6d2`) | executor + varredura mecânica de enumeração de parâmetros/contradição | Correções aplicadas aos 3 grupos e menores acima: comando exato paramétrico com os cinco destinos em toda enumeração (--superficies, --base, --raiz-estado, --log, --fuso ou --config com as cinco chaves superficies/base/raiz_estado/log/fuso) nos READMEs PT/EN (A7/A8/passo 5/B16/6.5/manual), docs e templates, comando literal testado executando (rodada da 11ª correção abaixo); uma verdade só para `rotina-*.md` sem fuso governante, igual ao passo 5 do prompt (não cria nessa instalação, nem se também faltar suporte a agendamento; a instrução só nasce com fuso governante e sem suporte a agendamento) no método, no guia e no como-funciona-junto; frase truncada recomposta, tabela manual EN do B15 com o destino completo de contas em branco com outro subcampo respondido, A1 EN com a frase de colisão com exceção aprovada/pasta protegida igual ao PT, script declarando o limite de DNS rebinding (validação resolve e a conexão resolve de novo; sem garantia contra rebinding com TTL zero) e restabelecimento com sucesso apagando o arquivo pendente antigo. **Amarração da versão atual, citável sem hash errado:** o commit de correção é `37ced416e147e9379d4f81b4c271a3e5a505affc`, filho direto do reprovado `861c6d2` em `main`; esta linha com o hash exato foi registrada pelo commit só-evidência seguinte, que tocou **somente** `docs/evidencias.md` — um commit não contém o próprio hash, por isso o hash citado é o do commit de correção, lido do histórico e nunca presumido. **Procedimento só-evidência verificável:** o commit só-evidência não muda material testado nenhum — a conferência é o diff dele, um arquivo só — e a versão a retestar é o hash citado, não o HEAD só-evidência. Após o reteste, o resultado entra citando esse mesmo hash pelo mesmo procedimento. Se um commit tocar qualquer outro arquivo, não é só-evidência: é versão nova, com linha própria. **Reteste por agente frio independente pendente** — o executor não retestou a própria correção. |

| 2026-12-31 | commit `37ced41` (11ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **9 grupos de gafe** — (1) guia com o formato de placeholder em chaves duplas como exemplo contra o zero literal instalado, sem substituição determinística conferida por contagem; (2) só A com B2/B7/B8 não aprovados sem destino fechado dos placeholders do IDENTITY/SOUL, com risco de aplicar destino de branco; (3) ramo sem Python/shell prometendo novidade sem linha de base e sem condicionar a (c)/(a) rejeitados nem aos destinos de pendência existentes; (4) agendamento existente de mesmo nome com definição diferente sem desfecho atualizar×preservar, com comando velho podendo monitorar destino antigo contra o valor governante aprovado; (5) rejeitar exceção sem remover/declarar restrições sinônimas em B5/B15/B17/A5, sem precedência entre rejeição expressa e silêncio; (6) script sem destinos derivados da base distintos (pendente/trava), sem barrar arquivo monitorado autorreferente e com ZoneInfo sem tzdata virando FALHA permanente para fuso válido; (7) demonstração PT/EN com destinos incompletos (backup/inventário, estado-coleta, log, Detail File de automações); (8) tabela manual/guia com subcampos de B5–B7, B11–B13 e B15 (conta em branco com outro subcampo respondido) divergindo do prompt; (9) trava órfã sem dono/heartbeat sem critério mtime/espera de recuperação sem roubar trava viva. |
| 2026-12-31 | commit `96aa753` (12ª correção estrutural, sobre `37ced41`) | executor + varredura mecânica de guardrails/contradição | Correções aplicadas aos 9 grupos acima: (1) notação de exemplo só `‹ASSIM›` sem chaves duplas em guia/README PT/EN e substituição determinística de placeholder com varredura de contagem zero registrada (valor governante, seção pendente nomeada ou linha/seção apagada pelo destino fechado); (2) só A com B2/B7/B8 não aprovados com destino fechado de cada placeholder do IDENTITY/SOUL como seção pendente nomeada, sem destino de branco aplicado; (3) ramo sem Python/shell condicionado a (c) vigente (exige (a)), novidade sem base nunca prometida (referência manual inicial declarada) e pendência só em destino existente; (4) agendamento existente de mesmo nome atualizado no lugar para o valor governante aprovado executável, sem comando velho monitorando destino antigo nem duplicação, ou pendência exata declarada; (5) exceção rejeitada removendo restrição sinônima de padrão/silêncio em B5/B15/B17/A5 e restrição expressa da pessoa declarada como regra escopada, com precedência rejeição expressa × silêncio; (6) script com destinos derivados da base distintos, arquivo monitorado autorreferente e log autorreferente como FALHA código 2, e fuso IANA válido sem tzdata no ramo nomeado sem-tzdata sem FALHA permanente (rodada da 12ª abaixo, 14 execuções locais, só códigos 0/2); (7) demonstração PT/EN com destinos completos (backup/inventário, os 4 docs de metodo/, estado-coleta, log, Detail Files de projetos e automações); (8) tabela do guia e tabela manual EN com subcampos de B5, B6, B7, B11, B12, B13 e B15 conta em branco iguais ao prompt; (9) trava órfã sem dono/heartbeat com critério mtime+espera e recuperação sem roubar trava viva, no outbox, no método e no auditor. **Amarração da versão atual:** o commit de correção é `96aa753215ee7647fe4d7f14aa24603035f9c44f`, filho direto de `d483217` (HEAD só-evidência da 11ª) na `main`; esta linha com o hash exato foi registrada pelo commit só-evidência seguinte, tocando somente `docs/evidencias.md` — a versão a retestar é `96aa753`, não o HEAD só-evidência. **Reteste de agente frio independente pendente** — o executor não retestou a própria correção. |

| 2026-12-31 | commit `96aa753` (12ª correção estrutural) | agente frio independente | **Reprovou:** 2 comandos ✅, bloco agrupado de 29 itens ✅, **7 grupos de gafe** — (1) agendamento existente preservar×atualizar sem verdade única determinística; (2) AGENTS regra 15 sem o critério mtime+espera da trava sem dono do método/OUTBOX; (3) comando literal sem quoting/escape para espaço, aspas, $, ; e quebra de linha em caminho e em `--proprio`; (4) mensagens de saída e log do script em português fora da lista de exceções técnicas; (5) token no caminho (path) da URL sem rejeição nem máscara, podendo baixar/gravar/logar; (6) autorreferência por symlink sem realpath em destinos, arquivo monitorado e log; (7) evidência EN sem a amarração de hash idêntica à linha PT da 12ª correção. Menores: AGENTS regra 8 com remissão à regra 7 sem condicionar a (c), regra 7 com mensal/roteiro sem condicionar a (h), fuso IANA sem barra rejeitado sem tzdata, `--confirmar-base` sem pendente sem retorno fechado, parâmetro repetido sem regra. |
| 2026-12-31 | commit `455449f` (13ª correção estrutural, sobre `96aa753`) | executor + varredura mecânica de guardrails/contradição | Correções aplicadas aos 7 grupos e menores acima: (1) agendamento existente com verdade única campo a campo (correção expressa atualiza só o campo corrigido depois do backup; silêncio preserva o campo existente como governante registrado e propagado; sem duplicar) em README PT/EN, método e guia; (2) AGENTS regra 15 com o critério mtime+espera da trava sem dono idêntico ao método/OUTBOX; (3) comando literal com quoting de aspas simples (espaço, aspas, $, ; e quebra de linha literais em caminho e `--proprio`, testado em shell POSIX, rodada abaixo); (4) saída e log do script só com tokens neutros (reason=/item=/detail=/tz=/mode=/exit=/output=), sem português fora da lista de exceções; (5) token no caminho (path) da URL rejeitado e mascarado sem baixar, gravar ou logar o valor; (6) autorreferência por symlink via realpath em destinos, arquivo monitorado e log como FALHA; (7) amarração de hash da 12ª idêntica em PT/EN. Menores: AGENTS regra 8 remissão condicionada a (c), regra 7 mensal/roteiro condicionados a (h), fuso IANA sem barra válido sem tzdata, `--confirmar-base` sem pendente com retorno fechado, parâmetro repetido e chave JSON duplicada como FALHA. **Amarração da versão atual:** o commit de correção é `455449fe2baac1eccb6105e543c3151162661fce`, filho direto de `09cdb8b` (HEAD só-evidência da 12ª) na `main`; esta linha com o hash exato foi registrada pelo commit só-evidência seguinte, tocando somente `docs/evidencias.md` — a versão a retestar é `455449f`, não o HEAD só-evidência. **Reteste de agente frio independente pendente** — o executor não retestou a própria correção. |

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
| 2026-12-31 | commit `53d9ab9` (8th structural fix) | independent cold agent | **Failed:** 2 commands ✅, grouped block of 29 items ✅, **3 flaw groups** — (1) an uninformed timezone with no closed branch across config/script/baseline/step 4g/step 6.5/auditor, risking invented UTC or a permanent FALHA and mechanism (c) with neither an executable destination nor a coherent pending state everywhere; (2) B-only approval with no closed record destination, without making clear that no A template/mechanism/exception/table is installed and which files are writable; (3) a corrected language on the PT path with no item-by-item technical-exceptions list in the PT prompt and the step-1 files, no single auditor criterion, and the EN demo with an incomplete superficies.json formula. |
| 2026-12-31 | commit `62128a1` (9th structural fix, on `53d9ab9`) | independent cold agent | **Failed:** 2 commands ✅, grouped block of 29 items ✅, **3 flaw groups** — (1) only-A / partial A+B approval with no deterministic governing-file map: an unapproved B item's blank could be applied (additional exception/folder/name invented or declared absent, section deleted) with no named pending section and no auditor pending variant with zero placeholders; (2) a corrected language whose stop phrase had no approvable equivalent within the 2 commands (exact text generated without approval, or an extra question) and, in EN, an unknown response language with no closed A3/A5 branch; (3) the technical list without backticks/code on rendered surfaces (evidence and EN manual), with `<slug>` and similar invisible in GitHub rendering, and no named caveat for absent Python/shell. Fixes that version had applied to the previous 3 groups: a no-governing-timezone branch with config fuso="não informado" literal accepted by the script (executable collection/provisional baseline/final baseline/silence test, no-offset log, never UTC or a permanent FALHA, routines declared pending timezone); a no-A-approved branch whose only writable file is ~/workspace/musimax-dados-aprovados.md, with no template/mechanism/exception/table/merge installed; a single item-by-item technical-exceptions list in the PT and EN prompts, in the step-1 files, and in the auditor's single criterion, and PT/EN demos with the complete superficies.json formula. Kept: 2 commands, the 29-item block, the viral format, sanitization, no spending, no history rewrite, a ZIP with 16 text files and no social-preview.png, and the single footer invite in each README. **Version tied to the commit:** the exact hash is the `main` HEAD containing this page, read in the repository, the direct child of the failed commit `53d9ab9`; a later evidence-only commit updating only this page does not change the tested version, which remains the immediately preceding commit, cited by hash in the retest record — verifiable in the public history. **Independent cold-agent retest pending** — no result is claimed before it, and the executor did no retest. |
| 2026-12-31 | commit `861c6d2` (10th structural fix, on `62128a1`) | executor + mechanical rendering/duplication/contradiction sweep | Fixes applied to the 3 groups above: deterministic only-A / partial A+B map in the governing files (approved-and-blank B item uses its blank destination; unapproved B item never uses a blank or presumed value and stands as a named pending section per item, with no invented additional exception/folder/name and no deleted section; auditor pending variant with zero placeholders inside pending sections too); corrected language with an approvable stop-phrase rule inside the 2 commands (the person's exact phrase, the literal equivalent approved by the A3 rule, or the named pending section when there is no unambiguous equivalent; no exact text without approval and no extra question) and EN closed branch for unknown response language (the prompt's English and `STOP EVERYTHING` govern without an explicit correction); single technical list in backticks/code item by item on every surface (prompt, step-1 files, evidence, PT/EN manual, and auditor criterion, identical list), `<slug>` and similar visible when rendered, and the named no-Python/shell branch (script/config installed, collection/baseline/silence neither executed nor claimed, pending item named, auditor not failing the install for the missing execution). **Independent cold-agent retest pending** — the executor did not retest its own fix. **Failed the cold retest:** 2 commands ✅, grouped block of 29 items ✅, **3 flaw groups** — (1) the exact parametric command missing `--fuso` in A7/A8/step 5/B16/6.5/manual of the PT/EN READMEs (four destinations enumerated where the script requires five); (2) the operational method saying to create a `rotina-*.md` instruction with no timezone informed and, in the next sentence, not to create one with no governing timezone; (3) this page with no citable tie to the current version (the 10th-fix row with no hash and no verifiable evidence-only commit procedure). Minors: a truncated sentence in how-it-works-together, the EN manual B15 row incomplete for blank accounts with another subfield answered, EN A1 missing the PT collision sentence for exceptions/folders, and the script neither declaring the DNS-rebinding limit in the host check nor clearing the old pending file on a successful re-establishment. |
| 2026-12-31 | commit `37ced41` (11th structural fix, on `861c6d2`) | executor + mechanical parameter-enumeration/contradiction sweep | Fixes applied to the 3 groups and minors above: the exact parametric command with the five destinations in every enumeration (--superficies, --base, --raiz-estado, --log, --fuso, or --config with the five keys superficies/base/raiz_estado/log/fuso) across the PT/EN READMEs (A7/A8/step 5/B16/6.5/manual), docs, and templates, the literal command tested by executing it (11th-fix round below); a single truth for `rotina-*.md` with no governing timezone, the same as prompt step 5 (none created in that install, not even if scheduling support is also missing; the instruction is born only with a governing timezone and no scheduling support) in the method, the guide, and how-it-works-together; the truncated sentence restored, the EN manual B15 row with the complete destination for blank accounts with another subfield answered, EN A1 with the approved-exception/protected-folder collision sentence the same as PT, the script declaring the DNS-rebinding limit (validation resolves and the connection resolves again; no guarantee against zero-TTL rebinding) and a successful re-establishment deleting the old pending file. **Current-version tie, citable with no wrong hash:** the fix commit is `37ced416e147e9379d4f81b4c271a3e5a505affc`, the direct child of the failed `861c6d2` on `main`; this row with the exact hash was recorded by the following evidence-only commit, which touched **only** `docs/evidencias.md` — a commit does not contain its own hash, so the cited hash is the fix commit's, read from the history and never presumed. **Verifiable evidence-only procedure:** the evidence-only commit changes no tested material — the check is its diff, one file only — and the version to retest is the cited hash, not the evidence-only HEAD. After the retest, the result is recorded citing that same hash by the same procedure. If a commit touches any other file, it is not evidence-only: it is a new version, with its own row. **Current-version tie:** the fix commit is `96aa753215ee7647fe4d7f14aa24603035f9c44f`, the direct child of `d483217` (the 11th fix's evidence-only HEAD) on `main`; this row with the exact hash was recorded by the following evidence-only commit, touching only `docs/evidencias.md` — the version to retest is `96aa753`, not the evidence-only HEAD. **Independent cold-agent retest pending** — the executor did not retest its own fix. |

| 2026-12-31 | commit `37ced41` (11th structural fix) | independent cold agent | **Failed:** 2 commands ✅, grouped block of 29 items ✅, **9 flaw groups** — (1) the guide writing the double-brace placeholder format as an example against the literal installed zero, with no deterministic substitution checked by count; (2) only-A with B2/B7/B8 unapproved and no closed destination for the IDENTITY/SOUL placeholders, risking a blank destination being applied; (3) the no-Python/shell branch promising news with no baseline and unconditioned on rejected (c)/(a) and on existing pending-item destinations; (4) an existing same-name schedule with a different definition and no update-vs-preserve outcome, an old command able to monitor an old destination against the approved governing value; (5) rejecting an exception without removing/declaring synonymous restrictions in B5/B15/B17/A5, with no precedence between express rejection and silence; (6) the script with no distinct base-derived destinations (pending/lock), no bar on a self-referential monitored file, and ZoneInfo without tzdata becoming a permanent FALHA for a valid timezone; (7) the PT/EN demo with incomplete destinations (backup/inventory, estado-coleta, log, automations Detail File); (8) the manual/guide table with B5–B7, B11–B13, and B15 subfields (blank account with another subfield answered) diverging from the prompt; (9) an orphan lock with no owner/heartbeat and no mtime/wait recovery criterion that never steals a live lock. |
| 2026-12-31 | commit `96aa753` (12th structural fix, on `37ced41`) | executor + mechanical guardrail/contradiction sweep | Fixes applied to the 9 groups above: (1) example notation only as `‹LIKE_THIS›` with no double braces in the guide and PT/EN READMEs, and deterministic placeholder substitution with a recorded zero-count sweep (governing value, named pending section, or line/section deleted by the closed destination); (2) only-A with B2/B7/B8 unapproved giving every IDENTITY/SOUL placeholder a closed destination as a named pending section, with no blank destination applied; (3) the no-Python/shell branch conditioned on (c) in force (requiring (a)), news without a baseline never promised (declared initial manual reference), and pending items only in existing destinations; (4) an existing same-name schedule updated in place to the executable approved governing value, with no old command monitoring an old destination and no duplication, or an exact pending item declared; (5) a rejected exception removing synonymous default/silence restrictions in B5/B15/B17/A5 and the person's express restriction declared as a scoped rule, with express-rejection-vs-silence precedence; (6) the script with distinct base-derived destinations, self-referential monitored file and self-referential log as code-2 FALHA, and a valid IANA timezone without tzdata in the named no-tzdata branch with no permanent FALHA (12th round below, 14 local runs, codes 0/2 only); (7) the PT/EN demo with complete destinations (backup/inventory, the 4 metodo/ docs, estado-coleta, log, projects and automations Detail Files); (8) the guide table and the EN manual table with B5, B6, B7, B11, B12, B13, and B15 blank-account subfields the same as the prompt; (9) an orphan lock with no owner/heartbeat under an mtime+wait criterion and recovery that never steals a live lock, in the outbox, the method, and the auditor. **Current-version binding:** the fix commit is `96aa753215ee7647fe4d7f14aa24603035f9c44f`, direct child of `d483217` (the 11th evidence-only HEAD) on `main`; this line with the exact hash was recorded by the following evidence-only commit, touching only `docs/evidencias.md` — the version to retest is `96aa753`, not the evidence-only HEAD. **Independent cold-agent retest pending** — the executor did not retest its own fix. |

| 2026-12-31 | commit `96aa753` (12th structural fix) | independent cold agent | **Failed:** 2 commands ✅, grouped block of 29 items ✅, **7 flaw groups** — (1) existing schedule preserve×update with no single deterministic truth; (2) AGENTS rule 15 without the method/OUTBOX mtime+wait criterion for an ownerless lock; (3) literal command with no quoting/escaping for space, quotes, $, ;, and line breaks in paths and in `--proprio`; (4) script output and log messages in Portuguese outside the technical-exception list; (5) token in the URL path with no rejection or masking, able to be fetched/written/logged; (6) symlink self-reference with no realpath across destinations, monitored file, and log; (7) EN evidence without the hash binding identical to the PT 12th-fix line. Minors: AGENTS rule 8 referencing rule 7 unconditioned on (c), rule 7 monthly/roadmap unconditioned on (h), slashless IANA timezone rejected without tzdata, `--confirmar-base` with no pending file and no closed return, repeated parameter with no rule. |
| 2026-12-31 | commit `455449f` (13th structural fix, on `96aa753`) | executor + mechanical guardrail/contradiction sweep | Fixes applied to the 7 groups and minors above: (1) existing schedule under a single field-by-field truth (an express correction updates only the corrected field after the backup; silence preserves the existing field as the recorded, propagated governing value; no duplication) across the PT/EN READMEs, method, and guide; (2) AGENTS rule 15 with the ownerless-lock mtime+wait criterion identical to the method/OUTBOX; (3) literal command with single-quote quoting (space, quotes, $, ;, and line breaks literal in paths and `--proprio`, tested in a POSIX shell, round below); (4) script output and log with neutral tokens only (reason=/item=/detail=/tz=/mode=/exit=/output=), no Portuguese outside the exception list; (5) token in the URL path rejected and masked without fetching, writing, or logging the value; (6) symlink self-reference via realpath across destinations, monitored file, and log as FALHA; (7) 12th-fix hash binding identical in PT/EN. Minors: AGENTS rule 8 reference conditioned on (c), rule 7 monthly/roadmap conditioned on (h), slashless IANA timezone valid without tzdata, `--confirmar-base` with no pending file under a closed return, repeated parameter and duplicate JSON key as FALHA. **Current-version binding:** the fix commit is `455449fe2baac1eccb6105e543c3151162661fce`, direct child of `09cdb8b` (the 12th evidence-only HEAD) on `main`; this line with the exact hash was recorded by the following evidence-only commit, touching only `docs/evidencias.md` — the version to retest is `455449f`, not the evidence-only HEAD. **Independent cold-agent retest pending** — the executor did not retest its own fix. |

## Testes do script de coleta

As contagens abaixo são **rodadas distintas, rotuladas** — não se somam
nem se contradizem: cada rodada exercitou a versão do script da sua
correção, com o seu conjunto de casos.

**Rodada da 13ª correção (2026-12-31, agendamento campo a campo nos docs; script com tokens neutros de saída/log, token no caminho rejeitado e mascarado sem baixar, autorreferência por symlink via realpath, parâmetro repetido/chave JSON duplicada como FALHA, fuso IANA sem barra sem tzdata, confirmar sem pendente com retorno fechado e comando literal com quoting executado em shell POSIX com caminho contendo espaço, aspas simples e duplas, $, ; e quebra de linha, inclusive `--proprio` com quebra de linha): 32 execuções locais registradas**, saída real do script:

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

**Rodada da 12ª correção (2026-12-31, destinos derivados/autorreferência/sem-tzdata: log igual ao pendente derivado, monitorado igual a base/log, duplicado resolvido, config dentro da trava, fuso válido sem tzdata simulado com PYTHONTZPATH inexistente): 14 execuções locais registradas**, saída real do script:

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

**Rodada da 11ª correção (2026-12-31, comando literal paramétrico com os cinco destinos --superficies/--base/--raiz-estado/--log/--fuso executado como escrito no README, placeholders substituídos por caminhos absolutos; restabelecimento com sucesso apaga o pendente antigo): 11 execuções locais registradas**, saída real do script:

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

**Rodada da 9ª correção (2026-12-31, ramo sem fuso governante: config fuso="não informado" literal, log sem deslocamento, nunca UTC): 11 execuções locais registradas**, saída real do script:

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

**Rodada da 8ª correção (2026-12-31, script atual desta versão: segredo em query/fragmento rejeitado e mascarado, config/superficies vazio/incompleto como FALHA, primeira execução fechando em SEM_NOVIDADE literal): 15 execuções locais registradas**, saída real do script, token mascarado, log bruto da rodada (2 disparos sem destino de log extraível — config vazio e nenhum parâmetro — não geram linha de log, como declarado no script; os outros 13 geram):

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

**Rodada da 7ª correção (2026-12-31, base pendente/confirmação, restabelecimento só do próprio, log de todo disparo, fuso, trava, token mascarado): 14 execuções locais registradas**, log bruto da rodada:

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

**13th-fix round (2026-12-31, field-by-field schedule truth in the docs; script with neutral output/log tokens, path token rejected and masked without fetching, symlink self-reference via realpath, repeated parameter/duplicate JSON key as FALHA, slashless IANA timezone without tzdata, confirm with no pending file under a closed return, and the literal command with quoting executed in a POSIX shell with a path containing space, single and double quotes, $, ;, and a line break, including `--proprio` with a line break): 32 recorded local runs** — initial collection (2 NOVIDADE reason=new_item), confirm (0 BASE_CONFIRMADA), silence (0 SEM_NOVIDADE), confirm with no pending file and no news (0 SEM_NOVIDADE), confirm with no pending file and news (2 FALHA reason=confirm_no_pending), changed/confirm (2/0), repeated parameter and repeated flag (2 reason=repeated_parameter), --parameter=value form (0), missing value (2 reason=missing_value), five path-token URLs rejected masked with the secret absent from output, log, and pending file (2 reason=url_sensitive_parameter), restore/confirm (0/0), monitored symlink to base (2 reason=self_referential_item), duplicate via symlink (2 reason=duplicate_resolved_item), log symlink to base and coincident destinations via symlink (2 reason=log_self_referential/coincident_destinations, base untouched), EST5EDT/UTC/Factory/America/Sao_Paulo without tzdata (0, tz=<zone>-no-tzdata in the log) and Foo without tzdata (2 reason=invalid_timezone), duplicate config key (2 reason=duplicate_json_key), and the quoted literal command collecting/confirming/restoring the own item with a line break/silence (2/0/0 BASE_RESTABELECIDA/0, tz=not-informed, mode=restore in the log, no injected command executed). No code other than 0/2, no stderr.

**12th-fix round (2026-12-31, derived destinations/self-reference/no-tzdata: log equal to the derived pending file, monitored file equal to base/log, resolved duplicate, config inside the lock, valid timezone without tzdata simulated with a nonexistent PYTHONTZPATH): 14 recorded local runs** — initial collection (2), confirm baseline (0), silence (0), log equal to the derived pending file as self-referential-log FALHA (2, nothing written there), monitored base and monitored log as self-referential FALHA (2 each), resolved duplicate a.md/./a.md (2), superficies.json itself monitored as new item (2), confirm (0), final silence (0), invalid timezone with tzdata present (2), valid timezone without tzdata closing on SEM_NOVIDADE (0, log stamped fuso=America/Sao_Paulo-sem-tzdata with no offset), non-IANA-shaped timezone without tzdata (2), config inside the lock (2). No code other than 0/2. The raw PT log above is the round's record.

**11th-fix round (2026-12-31, the literal parametric command with the five destinations --superficies/--base/--raiz-estado/--log/--fuso executed as written in the README, placeholders replaced by absolute paths; a successful re-establishment deletes the old pending file): 11 recorded local runs** — literal five-parameter first collection (2), confirm baseline (0 BASE_CONFIRMADA), silence (0 SEM_NOVIDADE), change generating the pending file under fuso="não informado" (2), re-establish own item with an external change pending (2, external not absorbed), confirm after the report (0), final silence (0), own change generating the pending file (2), re-establish own item clearing the old pending file (0 BASE_RESTABELECIDA, pending file present before and absent after), silence after re-establishing (0), and the four-parameter command without --fuso — the docs defect — as FALHA code 2 naming the missing fuso. The silent log wrote 11 lines, stamped in the approved timezone or with no offset labeled fuso=não-informado/sem-fuso; no invented UTC. No code other than 0/2.

**9th-fix round (2026-12-31, no-governing-timezone branch: config fuso="não informado" literal, no-offset log, never UTC): 11 recorded local runs** — sentinel first collection new item (2), sentinel repeat not absorbing (2), sentinel confirm provisional baseline (0 BASE_CONFIRMADA), sentinel literal silence (0 SEM_NOVIDADE), sentinel change detected (2), sentinel own-item re-establishment (0 BASE_RESTABELECIDA), sentinel silence after re-establishment (0), invalid timezone parameter beating config (2 FALHA), config without timezone (2), valid IANA timezone silence (0), unknown argument logging the sentinel (2); silent log wrote 11 lines, 8 labeled fuso=não-informado with a no-offset stamp, 1 fuso=Nao/Existe with no offset, 1 fuso=sem-fuso with no offset, 1 fuso=America/Sao_Paulo with -03:00, and no UTC or +00:00 anywhere in the log. The raw PT log above is the round's record.

**8th-fix round (2026-12-31, this version's current script: query/fragment secrets rejected and masked, empty/incomplete config/superficies as FALHA, first run closing on literal SEM_NOVIDADE): 15 recorded local runs** — first collection new item (2), repeated collection not absorbing (2), confirm provisional baseline (0 BASE_CONFIRMADA), literal silence (0 SEM_NOVIDADE), auth/key/fragment-token URLs rejected masked (2 each, no secret in baseline/pending/log), empty superficies (2), incomplete superficies (2), empty config (2), config without timezone (2), no config or parameters (2), external change (2), confirm after report (0), final literal silence (0); silent log wrote 13 lines (the empty-config and no-parameter dispatches have no extractable log destination, as declared in the script). The raw PT log above is the round's record, with the real output of the current script and masked tokens.

**7th-fix round (2026-12-31, pending baseline/confirmation, own-item-only re-establishment, every-dispatch log, timezone, lock, masked token): 14 recorded local runs** — new item (2), repeated collection not absorbing (2), confirm (0 BASE_CONFIRMADA), silence (0), external change (2), own-item re-establishment with external news pending (2, external not absorbed), external news persists (2), confirm after report (0), final silence (0), unknown argument logged (2), invalid timezone (2), token URL rejected masked (2), concurrent lock (2), unknown own item (2); silent log wrote 14 lines, none containing the token. The raw PT log above is the round's record.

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
- The title "Before, Muse agreed with you. Now it tells the truth." is
  the system's design promise, not an absolute guarantee — the honest
  limits are in the README.

---

<sub>Parte do [MusiMax](https://github.com/GabrielBranquinho/musimax) — ambiente primeiro, automação depois. / Part of [MusiMax](https://github.com/GabrielBranquinho/musimax) — environment first, automation later.</sub>
