# Agente de Especificação — o portão antes de executar

IDIOMA E EXCEÇÕES TÉCNICAS (critério único, o mesmo no cabeçalho do prompt de instalação, nos
arquivos do passo 1 e no auditor): a prosa instalada vai no idioma aprovado (A3/B4; corrigir o
idioma traduz fielmente templates/docs, que estão em português); as exceções técnicas nomeadas ficam
exatamente como escritas em qualquer idioma, nunca traduzidas nem apagadas, item a item: `SOUL.md`,
`IDENTITY.md`, `MEMORY.md`, `AGENTS.md`, `ESTADO-FRENTE.md`, `OUTBOX.md`, `INDICE-ESTADO.md`,
`metodo-operacional.md`, `agente-de-especificacao.md`, `como-funciona-junto.md`,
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
saída, log nem nome de campo, que seguem os tokens neutros desta lista). Fora dessa lista, do dado
citado da pessoa e de nome próprio/URL, português restante em instalação em outro idioma é defeito
que o auditor aponta; os estados do outbox e o valor literal "não informado" da chave fuso são
glossados uma vez, no idioma aprovado, onde aparecerem primeiro. Aprovação só A ou A+B parcial segue
o mapa determinístico do passo 3 do prompt: item B aprovado em branco usa o destino de branco do
próprio item; item B não aprovado nunca usa destino de branco nem valor presumido — a parte
dependente fica como seção pendente nomeada ("Pendente de aprovação — `B<n>` (`<tema>`): nenhum
dado, destino de branco ou valor presumido aplicado") nos arquivos governantes indicados no mapa,
sem placeholder, sem "nenhuma adicional" (B18), sem "nenhuma declarada" (B16), sem nome inventado
(B1/B2), sem seção apagada de B5–B15 não aprovado e sem ficha, Detail File, automação ou fuso de
item não aprovado; o auditor usa a variante pendente desse mapa, com zero placeholder também nas
seções pendentes. Idioma corrigido na resposta não gera pergunta extra nem frase exata sem
aprovação: a frase de parada é a exata escrita pela pessoa, ou o equivalente literal aprovado pela
regra do A3, ou a seção pendente nomeada quando não houver equivalente inequívoco; o idioma da
resposta, sozinho, não corrige o A3. RAMO SEM PYTHON/SHELL (nomeado e condicionado): só existe se o
mecanismo (c) estiver vigente — o que exige (a) vigente; (c) rejeitado, ou caído porque (a) foi
rejeitado, o ramo não se aplica: nenhum script, config ou `superficies.json` é instalado por este
ramo, nenhuma rotina diária de leitura é criada e nenhuma pendência de Python/shell é declarada. Com
(c) vigente e sem interpretador `python3` ou sem shell/executor capaz de rodar o comando exato
aprovado, script, config e `superficies.json` são instalados e o comando fica registrado, mas
coleta, linha de base, teste de silêncio e teste de executor NÃO são executados nem prometidos; a
pendência é nomeada só em destinos existentes nesse ramo (índice, ficha de instalação, MEMORY,
AGENTS e relatório — sem (a) não há índice nem ficha, e sem (a) o (c) caiu, logo o ramo nem abre).
Novidade sem base não se promete: sem linha de base executada, a rotina diária de despertar, com
fuso e canal aprovados, lê as superfícies registradas e compara só contra o último registro manual
de referência gravado na ficha de instalação e no índice (superfícies lidas, data/hora e fato
observado); na primeira leitura, sem referência anterior, grava essa referência e reporta
"referência manual inicial registrada — novidade anterior não aferível", sem alegar novidade nem
silêncio; nas seguintes, só reporta diferença contra essa referência ou falha de leitura,
atualizando a referência depois de reportar; sem destino gravável para a referência, reporta o
estado lido a cada rodada declarando novidade não detectável — nunca silêncio como se fosse
`SEM_NOVIDADE`. O auditor confere a pendência nomeada, a referência manual e a ausência de evidência
falsa, sem reprovar pela execução ausente; quando houver Python/shell, a linha de base final e o
teste de silêncio rodam antes de qualquer alegação de silêncio. Sem A aprovado ("só B", "só B1–B8"
ou B/C sem A), este arquivo não é instalado nem copiado: o único arquivo de destino desse ramo é
~/workspace/musimax-dados-aprovados.md (se ele já existir, antes de acrescer qualquer seção: backup
datado com INVENTARIO.md só dele, conferido por leitura de volta — arquivo existente nunca é
acrescido sem backup; inexistente, é criado sem backup, porque não há o que perder; o backup desse
arquivo é a única outra escrita do ramo), e nenhum template, mecanismo, exceção, tabela ou fusão
entra.

> **Em uma frase:** antes de delegar, publicar, escrever fora do chat ou abrir
> várias frentes ao mesmo tempo, o agente transforma a sua ordem curta numa
> ficha curta e conferível — o que vai mudar, o que não vai ser tocado, como
> saber que terminou, em que ordem, até onde pode ir e o que fazer se travar.

Este documento é a parte do **sistema MusiMax** que explica esse portão. Na
instalação, ele é copiado para o destino persistente
`~/workspace/musimax-estado/metodo/agente-de-especificacao.md` — caminho
padrão aprovado (A7 do bloco); local corrigido na calibração substitui
todas as ocorrências —, junto do método completo, do como-funciona-junto
e do guia de instalação/primeira semana, na mesma pasta, com placeholders
preenchidos (inclusive exceções aprovadas, adicionais e pastas
protegidas, com o mesmo texto de todos os arquivos governantes) e links
ajustados na cópia. Os exemplos fictícios rotulados deste documento
permanecem na cópia em `metodo/` como referência; em arquivo governante
instalado, exemplo fictício é apagado sempre. Se o mecanismo do portão
for rejeitado no item A1 do bloco, este documento é marcado na cópia
como não instalado e a regra 16 não entra no AGENTS. O comportamento
não depende de lembrar deste documento: a **regra resumida completa do
portão — gatilhos da seção 2, ficha da seção 3 e travas da seção 4 — fica
escrita no `AGENTS.md` instalado, regra 16**, e o `SOUL.md` instalado
(seção 8 e regra 11 da seção 14) **manda consultar** essa regra e este
arquivo local antes de delegar ou executar tarefa média/grande. A versão viva e completa da skill,
com histórico e medição,
mora na biblioteca de projetos
<https://github.com/GabrielBranquinho/projetos-muse>; sem caminho exato
declarado aqui, nenhuma fonte externa além deste documento é afirmada —
o texto vigente do portão é o deste documento e o da regra 16 instalada. Aqui fica a explicação de
como o portão se
encaixa no restante do sistema (veja
[como-funciona-junto.md](como-funciona-junto.md)).

---

## 1. O problema que o portão resolve

Ordens para um agente pessoal costumam ser curtas: "arruma o site", "publica
isso", "faz o plano todo". O agente, querendo ajudar, preenche as lacunas
sozinho — e é aí que nascem quatro defeitos de coordenação bem conhecidos:

| Defeito | Como aparece na prática | Custo típico |
|---|---|---|
| **Critério de aceite vago** | "Perfeito", "completo", "arrumado" não são conferíveis; o agente declara pronto e você descobre depois o que faltou. | Retrabalho e discussão sobre o que era "pronto". |
| **Paralelismo onde devia ser sequência** | Duas frentes mexem no mesmo repositório, conta ou arquivo ao mesmo tempo; uma move o chão da outra. | Verificação inválida, conflito, bloqueio por limite da plataforma. |
| **Escopo que cresce durante a validação** | Você está testando se uma automação funciona e, no meio, entra uma frente nova que muda o que está sendo medido. | Você nunca sabe se o que falhou foi a automação ou a mudança. |
| **Ordem sem prioridade nem parada** | Duas frentes disputam tempo e atenção; nenhuma tem condição de "para aqui e me avisa". | O agente insiste onde devia parar, ou para onde devia seguir. |

O portão não é um agente separado nem um programa novo: é um **papel** que o
agente coordenador (o que conversa com você) assume por alguns segundos antes
de delegar ou escrever fora. Ele especifica; depois executa ou delega.

## 2. Quando aplicar — e quando não

### Aplique antes de executar quando a ordem envolver qualquer um destes

- **Delegação** a um subagente, a outro coordenador ou ao navegador;
- **Escrita externa:** repositório, conta, mensagem a terceiro, publicação,
  agendamento de rotina;
- **Mais de uma frente** de trabalho ao mesmo tempo;
- **Critério vago:** "perfeito", "completo", "arruma tudo", "faz o plano todo";
- **Escopo novo** enquanto outra automação ou projeto está em validação.

### Não aplique

- Pergunta simples, conversa, leitura ou consulta;
- Tarefa única, reversível e de baixo risco (renomear um arquivo seu, resumir
  um texto, montar uma lista).

> **Portão em tudo vira burocracia.** Se cada "resume isso pra mim" gerasse uma
> ficha de seis campos, você pararia de ler as fichas — e o portão perderia
> exatamente a função dele, que é fazer você enxergar as decisões importantes.
> O critério é risco e irreversibilidade, não tamanho da frase.

## 3. A ficha de 6 campos

A ordem curta vira esta ficha antes de qualquer delegação:

| # | Campo | Pergunta que ele responde |
|---|---|---|
| 1 | **Resultado** | O que muda no mundo quando terminar, em uma frase? |
| 2 | **Fora do escopo** | O que explicitamente **não** será tocado? |
| 3 | **Pronto quando** | Qual critério mensurável e verificável encerra a tarefa? |
| 4 | **Ordem** | Sequencial ou paralela — e por quê? |
| 5 | **Limite** | Risco, gasto, prazo ou número máximo de tentativas? |
| 6 | **Se bloquear** | Parar e reportar, ou seguir com o resto independente? |

Regras de preenchimento:

- **"Perfeito" nunca é critério.** O campo 3 converte adjetivo em itens
  conferíveis: testes que passam, páginas lidas de volta, pendências listadas
  com nome. Se não dá para conferir, não é critério — é desejo.
- **Preencha pelo contexto tudo que der.** A ficha é mostrada curta (no máximo
  seis linhas) antes ou junto do início da execução, para você ver as decisões
  que foram tomadas por você.
- **Pergunte uma única vez, com opções,** só o campo cuja resposta muda o
  resultado. Nunca transforme a ficha em interrogatório: ficha que pergunta
  tudo é só a ordem curta devolvida com mais palavras.
- **O relatório final confere contra o campo 3, item a item:** confirmado,
  divergente ou não verificável, com evidência. Pendência não vira "passou".

### Exemplo preenchido (fictício)

> **Ordem da dona (fictícia):** "Marina, designer com estúdio próprio de identidade visual, pede:
> *atualiza a página de horários do estúdio e avisa no grupo de clientes*."

| Campo | Preenchimento |
|---|---|
| **1. Resultado** | Página de horários do estúdio publicada com o horário novo de sábado e aviso postado no grupo de clientes. |
| **2. Fora do escopo** | Não mexer em preços, fotos nem na página de serviços; não responder comentários do aviso. |
| **3. Pronto quando** | (a) página lida de volta já no ar mostrando "sábado 8h–14h"; (b) aviso visível no grupo com o mesmo horário; (c) nenhum outro horário antigo restante nas duas superfícies. |
| **4. Ordem** | Sequencial: primeiro a página, depois o aviso — o aviso aponta para a página, então publicar o aviso antes criaria uma janela com informação contraditória. |
| **5. Limite** | Sem gasto; no máximo 2 tentativas de publicação por superfície; concluir hoje. |
| **6. Se bloquear** | Se a página não publicar, **não** postar o aviso; reportar o erro exato e aguardar. Se só o grupo bloquear, a página fica no ar e o bloqueio é reportado. |

Repare no que a ficha fez: a ordem tinha 12 palavras e escondia três decisões
(ordem entre as superfícies, o que fazer se uma falhar, o que não tocar). A
ficha expôs as três **antes** de qualquer escrita — corrigir uma linha da
ficha custa segundos; corrigir um aviso já postado custa credibilidade.

## 4. Travas automáticas

Seis regras que valem sem precisar decidir caso a caso. Elas existem porque
cada uma já corresponde a um modo de falha concreto, não a prudência genérica.

### 4.1 Mesmo recurso = sequência

Mesmo repositório, mesmo provedor, mesma conta ou mesmo arquivo: **sempre
sequencial, nunca frentes paralelas**. Paralelo só entre recursos
independentes. O motivo é mecânico: duas frentes no mesmo recurso mudam o
estado que a outra está verificando, e plataformas limitam requisições por
conta — a frente "rápida" pode bloquear a frente que estava conferindo.

### 4.2 Quem faz não verifica

Implementador e verificador independente são papéis diferentes, em sequência.
Quem escreveu o texto, o código ou a publicação não declara sozinho que está
pronto: um segundo olhar confere contra o campo "Pronto quando" lendo a fonte
de volta (a página no ar, o arquivo salvo, o registro criado). Autoverificação
tende a conferir a intenção, não o resultado.

Sem o mecanismo (f) aprovado, esta trava é reescrita na instalação como autochecagem declarada do
executor contra o campo "Pronto quando", sem verificador independente — o portão (b) continua
inteiro no resto (gatilhos, ficha de 6 campos e demais travas), o risco alto da seção 5 troca o
verificador independente pela aprovação expressa da pessoa do ato exato, o loop da seção 6 vira
revisão do próprio executor declarada autochecagem e os limites da seção 7 perdem a verificação
independente — nenhum trecho deste documento promete auditor sem (f), e o mapa completo de remoção
está no item A1 do bloco.

### 4.3 Escopo novo em validação entra na fila

Enquanto uma automação está em validação (você ainda está medindo se ela
funciona), frente nova vai para a lista de ideias — salvo você declarar uma
exceção consciente. Um único experimento pequeno, reversível, isolado e sem
gasto pode coexistir, desde que tenha critério de parada definido **antes**.
Sem essa trava, todo teste vira um alvo móvel e nenhuma conclusão é confiável.

### 4.4 Baseline congelado não se troca

Durante a janela de validação, não altere instrumento de medição, pontuação
ou contagens esperadas sem registrar o motivo e o efeito na comparação.
Trocar a régua no meio não é proibido por purismo: é que, sem registro, o
"antes × depois" deixa de significar qualquer coisa.

### 4.5 Bloqueio declarado, não contornado

Aprovação expirada ou negada, limite de requisições (429), acesso negado
(403) e tela de login são **parada daquele item**: reporta-se o estado exato,
sem nova tentativa automática nem rota alternativa improvisada, e segue-se só
com o independente, se a ficha permitir. Contornar um bloqueio "para ajudar"
é como o agente transforma um problema pequeno e visível num problema maior
e invisível (conta limitada, ação duplicada, efeito incerto repetido).

### 4.6 Prioridade explícita em conflito

Se duas frentes disputarem tempo, recurso ou atenção, a ficha diz qual vence.
Sem prioridade declarada, a regra padrão é: **a frente em validação vence a
frente nova** — terminar de medir o que já começou vale mais que começar
outra coisa.

## 5. Risco por níveis

Nem toda tarefa merece o mesmo cuidado. O coordenador classifica o risco
**antes** de executar; o executor aponta os riscos operacionais da tarefa
dele; em risco alto, um verificador independente tenta encontrar o que os
dois deixaram passar.

| Nível | Quando | O que se faz |
|---|---|---|
| **Baixo** | Conversa, leitura, pergunta simples, tarefa única reversível. | Sem lista formal; atenção normal e verificação proporcional. |
| **Médio** | Delegação, escrita externa, múltiplas frentes, critério vago, escopo novo durante validação. | Listar internamente os 3 a 5 riscos principais, cada um com o tratamento abaixo. |
| **Alto** | Dinheiro, publicação, mensagem a terceiro, exclusão/cancelamento, credenciais, conta, repositório, dado pessoal, ação difícil de reverter. | Análise completa e verificador independente **antes** da ação irreversível, respeitadas as aprovações próprias de cada escrita. |

Para cada risco relevante, definem-se sete itens:

1. **Falha** — o que pode dar errado;
2. **Causa** — por que pode acontecer;
3. **Prevenção** — o que se faz antes para reduzir probabilidade ou impacto;
4. **Detecção** — sinal verificável de que a falha ocorreu ou está ocorrendo;
5. **Plano A** — correção pela rota principal, sem repetir ação de efeito
   incerto (se não sabe se a mensagem foi enviada, não envie de novo: confira);
6. **Plano B** — alternativa segura: contenção, reversão ou parada controlada;
7. **Parada** — condição em que não insistir, não contornar e reportar a você.

### Exemplo de risco tratado (fictício, continuando o da Marina)

| Item | Preenchimento |
|---|---|
| **Falha** | Aviso no grupo sai com o horário antigo. |
| **Causa** | Aviso montado a partir da conversa, não da página já publicada. |
| **Prevenção** | Ordem sequencial (página → leitura de volta → aviso copiado da página). |
| **Detecção** | Conferência do aviso postado contra o campo "Pronto quando" (item c). |
| **Plano A** | Editar o aviso no grupo com o horário correto e registrar a correção. |
| **Plano B** | Se não der para editar: postar correção curta no mesmo grupo, sem apagar o original em silêncio. |
| **Parada** | Se a página e o grupo divergirem e não houver fonte certa, parar e perguntar à dona qual horário vale. |

Duas honestidades importantes:

- **Não se promete que nada dará errado.** O objetivo é prevenir, detectar
  cedo, conter o dano e recuperar. Análise de risco que promete zero falha é
  marketing, não engenharia.
- **Plano B não autoriza violar limite.** Nenhuma alternativa pode furar
  aprovação, segurança ou instrução sua. Em bloqueio por aprovação negada,
  429, 403, login ou efeito externo incerto, para-se aquele item e verifica-se
  o estado antes de qualquer nova tentativa.

E um filtro de apresentação: você só vê os riscos que **mudam decisão, custo,
prazo ou exposição**. Os demais ficam na direção interna e no registro da
tarefa. Risco que não muda nada não merece a sua atenção — merece tratamento
silencioso.

## 6. Loop de revisão (quando a qualidade importa)

Para entregas em que "quase" não basta (texto público, documento importante,
código que outros vão usar), o portão ganha um ciclo:

```text
entrega inicial → revisor independente avalia contra o critério
                → reprovou? refaz e revisa de novo (limite definido antes; padrão: até 3 ciclos)
                → atingiu o critério ou o limite: entrega com o estado declarado
```

Cada ciclo consome tempo e tokens: declare o custo esperado quando o limite
estiver apertado e prefira **uma revisão única bem especificada** a loops
longos. Loop sem limite definido antes é só retrabalho com nome bonito.

## 7. Limites honestos do portão

- **Ele não lê a sua mente.** A ficha expõe as decisões que o agente tomou por
  você; se você não ler a ficha, o portão vira carimbo. Seis linhas é o teto
  justamente para caber na sua leitura.
- **Ele custa um pouco em toda tarefa média/alta.** A aposta é que custa menos
  que o retrabalho que evita — aposta que deve ser medida, não assumida:
  registre por algumas semanas quantas tarefas passaram pelo portão, quantas
  tiveram retrabalho e quantas perguntas tardias apareceram. Se a ficha não
  reduzir retrabalho, bloqueio e pergunta tardia, **simplifique ou aposente**
  e registre o motivo. Mecanismo que não se paga não merece ficar.
- **Ele não substitui aprovação.** Ficha preenchida não é autorização para
  furar exceção permanente aprovada — sempre decisão sua, com o mesmo
  texto em todos os arquivos governantes (SOUL, IDENTITY, AGENTS, MEMORY,
  índice, fichas, outbox, Detail Files e os 4 docs de `metodo/`), sem
  remissão no lugar do texto:
  ‹EXCECOES_APROVADAS› (padrão sem correção: (1) gastar qualquer valor; (2) comercial, proposta ou
  sensível; (3) excluir ou cancelar; (4) falar por você fora do texto aprovado; (5) tornar público o
  que é privado; (6) reescrever histórico — instrução de preenchimento, não texto instalado: na
  instalação esta parentética inteira sai sempre, aprovada, corrigida ou rejeitada qualquer exceção;
  fica só a lista final renumerada com a contagem dela, e exceção rejeitada/corrigida nunca
  sobrevive aqui nem como exemplo).
  Adicionais: ‹EXCECOES_ADICIONAIS› ("nenhuma adicional" só com A2 aprovado e B18 aprovado em branco
  (sem A2 ou B18 não aprovado: seção pendente nomeada, nunca essa frase), escrito
  assim). Pastas protegidas: ‹PASTAS_PROTEGIDAS› ("nenhuma declarada" só
  com A6/B16 aprovado em branco (não aprovado: seção pendente
  nomeada, nunca essa frase), escrito assim). Na precedência, exceção aprovada e pasta
  protegida governam sobre regra existente contrária, que fica suspensa
  e citada, nunca aplicada.
- **Ele não garante o resultado, garante o processo.** Plataforma sem
  permissão/acesso, aprovação parcial (com o mapa determinístico de seções pendentes nomeadas, sem
  destino de branco de item não aprovado), ramo sem Python/shell e conexão faltante são parada
  declarada daquele item, sem rota improvisada e sem prometer o todo
  instalado; aprovação sem A ("só B") não instala mecanismo nenhum e
  só escreve ~/workspace/musimax-dados-aprovados.md; sem fuso
  governante, script/base executáveis com config fuso="não informado"
  e rotinas pendentes de fuso, sem UTC inventado; resposta a terceiro sem texto aprovado fica
  rascunho
  pendente. Critério conferível + verificação independente + parada
  declarada reduzem o erro silencioso; não eliminam erro de julgamento
  sobre o que vale a pena fazer.

## 8. Como adotar no seu agente

1. Na instalação do MusiMax isto já vem feito: regra resumida completa no
   `AGENTS.md`, regra 16 (gatilhos da seção 2, ficha da seção 3, travas da
   seção 4, com o mesmo conteúdo destas seções), o `SOUL.md` mandando
   consultá-la antes de delegar ou executar tarefa média/grande, e este
   documento copiado para
   `~/workspace/musimax-estado/metodo/agente-de-especificacao.md` (junto do
   método completo, do como-funciona-junto e do guia). Na mão, copie os
   quatro para
   esses destinos e escreva a regra 16 no seu `AGENTS.md` — sem a regra no
   arquivo lido sempre e sem destino persistente, o portão é só uma ideia
   na conversa.
2. Na primeira semana, peça a ficha **explícita** em toda tarefa média/alta e
   leia as seis linhas antes de aprovar. É assim que você calibra o que o
   agente presume por você.
3. Depois, deixe a ficha explícita só para risco alto/irreversível e interna
   nas demais — o portão continua existindo, só para de ocupar a conversa.
4. Meça por 2–4 semanas (retrabalho, bloqueios, perguntas tardias) e decida
   com dados: manter, simplificar ou aposentar.

A biblioteca de projetos é <https://github.com/GabrielBranquinho/projetos-muse>;
sem caminho exato declarado aqui, este documento não afirma uma fonte
externa única da skill — o texto vigente do portão é o deste documento e
o da regra 16 instalada.
