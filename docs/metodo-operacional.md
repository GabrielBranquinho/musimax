# Método operacional — o clone do jeito de trabalhar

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
entra.  Quoting do comando literal aprovado, regra única: cada valor substituído é UM argumento; em
shell POSIX vai entre aspas simples, com cada aspas simples interna trocada por '\'' — espaço, aspas
duplas, $, ;, &, |, <, >, crase e quebra de linha dentro das aspas simples são literais, sem
expansão nem comando novo, e o mesmo vale para `--proprio '<item>'` (item com quebra de linha
inclusive) e --fuso 'não informado'; executor sem shell POSIX recebe a lista de argumentos (argv) ou
o --config, nunca o texto colado sem aspas. Valor começando com -- na forma com espaço (--proprio
'--algo') é aceito pelo parser; só token exatamente igual a parâmetro/flag conhecido conta como
valor ausente nessa forma e usa a forma `--proprio='<item>'`, que aceita qualquer valor não vazio.
Parâmetro repetido é FALHA reason=repeated_parameter (única exceção --proprio, que acumula; item
repetido conta uma vez), chave JSON duplicada na config, em superficies.json, na base ou no pendente
é FALHA reason=duplicate_json_key (na config/superficies, nenhuma linha de log — caso 5 dos cinco
casos sem linha; na base/pendente, linha de log normal com essa FALHA e base/pendente intactos,
salvo outro dos cinco casos), e valor na forma `--parâmetro=<valor>` também é um argumento só;
ambiguidade de invocação (repetido, duplicada, desconhecido, valor ausente) é fail-closed do log:
nenhuma linha escrita em destino nenhum, saída com FALHA reason=log_protected_unenumerable junto da
falha original, e --log sem valor nunca cai para o log da config. Saída e log do script são tokens
neutros em qualquer idioma (SEM_NOVIDADE/BASE_CONFIRMADA/BASE_RESTABELECIDA; NOVIDADE/FALHA
`reason=<código>` item=/detail= em texto JSON de uma linha só; log tz=/mode=/exit=/output=), sem
português fora da lista de exceções. --confirmar-base sem arquivo pendente: sem novidade,
SEM_NOVIDADE código 0 e nada confirmado; com novidade, FALHA reason=confirm_no_pending código 2.

> **Em uma frase:** princípios dizem o que é verdade; este método diz **como o
> trabalho anda sem quebrar** — ambiente preparado primeiro, automação depois,
> e nenhuma entrega declarada pronta sem estado externo atualizado, registro
> gravado antes e auditoria de um agente separado de quem executou.

Este documento é o coração operacional do MusiMax. Os quatro templates
(`SOUL.md`, `IDENTITY.md`, `MEMORY.md`, `AGENTS.md`) instalam a constituição, a
identidade, a memória e as convenções; este método instala o **processo**. Sem
ele, um agente recém-instalado confirma demais, pergunta o que já estava
decidido, declara "pronto" sem conferir e repete o erro que já foi corrigido
uma vez. Com ele, cada peça abaixo fecha uma dessas brechas.

Tudo aqui é genérico e adaptável por placeholders `‹ASSIM›` (notação de exemplo sem chaves duplas,
para o zero de placeholder instalado ser literal), cada um com
fonte ou padrão no bloco único da instalação (README, partes A/B): nenhum
dado de nenhuma pessoa real entra no método, e placeholder sem fonte usa
o destino escrito no item do bloco, subcampo a subcampo — nunca invenção.
Os exemplos usam uma pessoa fictícia (**Marina, designer com estúdio
próprio de identidade visual**), sempre rotulados como fictícios, só para
você ver cada regra funcionando preenchida: exemplo rotulado é permitido
neste documento e nos outros docs copiados para `metodo/`, e proibido em
arquivo governante instalado (SOUL, IDENTITY, MEMORY, AGENTS, índice,
fichas, outbox, Detail Files), onde é apagado na instalação. Caminho,
horário e nome de agendamento citados neste documento são os padrões
aprovados (A7/A8 do bloco): valor corrigido na calibração substitui todas
as ocorrências na cópia instalada, e o auditor confere contra os valores
aprovados, não contra estes padrões. Mecanismo rejeitado no item A1 do
bloco (letras (a)–(i), com quedas por dependência declaradas antes da
aprovação) é marcado na cópia instalada como "não instalado por rejeição
na calibração" onde este documento o descreve como vigente, e não ganha
destino nem regra nos arquivos governantes.

---

## 0. Ambiente primeiro, automação depois

**Linguagem fácil:** antes de mandar o agente automatizar qualquer coisa,
prepare a casa onde ele vai trabalhar. Automação construída sobre ambiente sem
regras só automatiza o erro — mais rápido e em mais lugares.

**Mecanismo técnico:** a ordem de instalação é uma dependência, não uma
preferência. Cada camada abaixo pressupõe a anterior:

| Ordem | Camada | O que fica pronto | Sem ela, o que quebra |
|---|---|---|---|
| 1 | Princípios (`SOUL.md`) | Verdade acima de concordância, fonte primária, fato ≠ inferência | O agente inventa e concorda para agradar |
| 2 | Identidade (`IDENTITY.md`) | Nome, tom, postura de interlocutor | Resposta genérica com cara de IA |
| 3 | Memória (`MEMORY.md`) | Quem você é, objetivos, decisões, exceções | Contexto repetido a cada conversa; chute sobre você |
| 4 | Convenções (`AGENTS.md`) | Este método virado regra de trabalho | "Pronto" sem conferência; erro repetido |
| 5 | Estado externo | Onde mora o registro de cada frente (ficha, checklist, quadro) | Progresso só "na cabeça" do agente |
| 6 | Portões | Especificação, registro antes da entrega, auditor, outbox | Delegação vaga, duplicação, autoauditoria |
| 7 | **Só então: automação** | Rotinas, vigias, scripts de coleta, publicações | — |

**Regra prática:** nenhuma automação nova entra antes de as camadas 1–6
existirem para a frente que ela vai tocar. Se você pedir uma automação num
ambiente ainda sem método, o agente primeiro instala o ambiente (com o bloco
único de padrões da instalação, seção 9) e só depois constrói a automação.

*Exemplo fictício:* Marina pede "responda os comentários do estúdio sozinho".
Ambiente primeiro = o agente instala princípios, memória (horários, serviços e preços do estúdio),
exceções (nunca prometer desconto sem ela decidir) e o registro da
frente "atendimento". Só depois a rotina de comentários nasce — já sabendo o
que pode responder e o que é decisão dela.

---

## 1. Estado externo sempre

**Linguagem fácil:** nada importante mora só na cabeça do agente. Se não está
escrito num lugar que você pode abrir e ler, não existe.

**Mecanismo:**

- Número, contagem, status e "está feito" só se afirmam a partir da **fonte
  conferida por leitura real** — nunca da memória da conversa. Sem conferência,
  o agente declara explicitamente: **"não conferido"**.
- Decisões, coerências entre superfícies (o mesmo número em dois lugares),
  números-fonte e distinções importantes ficam anotados em estado externo
  (destino padrão instalado: `~/workspace/musimax-estado/`, mapa em
  `INDICE.md`, ficha de cada frente em `frentes/<slug>/ESTADO.md`), de forma
  enxuta: **o fato e onde conferir**, não a transcrição inteira.
- Quem executa **atualiza o registro no mesmo ciclo** em que conclui ou muda
  qualquer coisa, **antes** de declarar pronto. Frentes paralelas só com estado
  externo comum atualizado: paralelismo sem registro compartilhado é proibido,
  porque é assim que duas frentes se contradizem sem ninguém perceber.
- Fato conferido, inferência e proposta são rotulados como o que são. Dado
  faltante se declara e se busca ou se pergunta — nunca se completa com o mais
  plausível apresentando como fato.

*Exemplo fictício:* em vez de "temos uns 40 projetos em aberto", o agente
lê a planilha de projetos, diz "38 projetos conferidos na planilha às 14h" e
registra na ficha da frente onde esse número mora. Na semana seguinte, outro
agente (ou o mesmo, sem a conversa) lê a ficha e sabe onde conferir.

---

## 2. Portão de especificação

**Linguagem fácil:** pedido curto não vira execução direta quando há delegação,
escrita para fora ou várias frentes. Primeiro vira especificação completa.

**Mecanismo:** antes de delegar a outro agente, escrever em sistema externo ou
abrir múltiplas frentes, o pedido é transformado em ficha com: resultado
esperado, fora do escopo, critério de pronto verificável, ordem de execução,
limites (tempo, custo, autonomia) e o que fazer se bloquear. Risco é avaliado
por nível: tarefa reversível e interna executa direto; escrita externa,
irreversível ou com o seu nome passa pelo portão. Isto é comportamento
instalado, não documento guardado: a regra resumida completa (gatilhos, ficha
de 6 campos, travas) fica escrita no `AGENTS.md` instalado, regra 16, e o
`SOUL.md` instalado manda consultá-la — e o detalhe em
`~/workspace/musimax-estado/metodo/agente-de-especificacao.md` — antes de
delegar ou executar tarefa média/grande. Detalhe completo em
[`agente-de-especificacao.md`](agente-de-especificacao.md).

*Exemplo fictício:* "divulga a revisão de freio" vira ficha: publicar em quais
canais, texto aprovado por quem, preço conferido onde, o que **não** prometer
(prazo de entrega), critério de pronto = link publicado lido de volta.

---

## 3. Script na frente do agente, agente supervisiona o script

Credencial em qualquer forma real (a mesma regra no README, no método, no guia, nos governantes e no
script): nome sem aspas com entidade HTML numérica/nomeada em texto e em pares de URL, separador
nomeado `&colon;`/`&equals;`, escape `\x3a`/`\x3d`, dois-pontos/igual de largura total, XML
`<password>valor</password>`, namespace (`<ns:password>`, dois-pontos em qualquer posição da
tag/atributo (`<:password>`, `<a:password:b>`), atributo sensível em tag comum e `ns:password=`) e
equivalentes, valor na primeira linha não vazia seguinte sem indentação (linhas em branco entre não
quebram; limite explícito: só essa linha, as seguintes não) quando a linha termina no separador sem
valor, homóglifo maiúsculo/minúsculo e tabela de homóglifos completa para a família (Σ e demais
gregos/cirílicos que imitam letra latina) normalizados antes da conferência em texto, URL e arquivo
e leetspeak no nome (`p4ssword`, `passw0rd`) e arquivo
`password-<segredo>`/`password.<segredo>`/`secret.<segredo>` (composição invertida: qualquer
separador não-alfanumérico depois de prefixo sensível mascara tudo depois do primeiro separador em
todo componente do caminho e da URL, preservando só a extensão final conhecida da lista sem valor —
`password.txt` sem valor fica, extensão antes do segredo, segredo curto como extensão final e
extensão desconhecida mascaram; espaço em texto solto vale igual a chave, `password <frase>` e
`secret.txt <frase>`; nome sensível com mais de 80 caracteres mascara igual; sobremáscara de
caminho/prosa declarada, `password-policy.txt` vira `password-***.txt` e a identidade fica pelo
hash) mascarado em saída/log e na chave `file:` da base/pendente com hash do item, sem quebrar
identidade nem duplicado; `author`, `monkey` e `passaporte` preservados. Limite declarado: segredo
opaco sem nome sensível reconhecível não é distinguível de dado público.

Pai, corrida e prazo (a mesma regra no README, no método, no guia, nos governantes e no script):
pasta pai inexistente só nasce componente a componente por `dir_fd` depois de fixar e conferir cada
ancestral contra os proibidos — nunca dentro da trava nem de destino proibido, na gravação atômica,
no log e na aquisição da trava; temporário conferido pelo fd (chmod/chown/xattr pelo fd, troca por
link/exchange atômico onde o sistema oferece, identidade do alvo conferida depois), hardlink com
contenção reconferida antes de truncar, log criado nunca apagado em erro (não leva linha alheia nem
a própria durável), posse da trava reconferida antes de cada escrita de pendente/base, janela
residual declarada onde o sistema não oferece troca atômica e contenção sem `/proc` (não-Linux)
fail-closed; prazo total de 900 segundos desde o disparo, cobrindo resolução, protegidos, trava,
base/pendente e coleta, e pasta pai enorme lida por `scandir` limitado em entradas e prazo interno;
trava nascida como pasta temporária única renomeada sem substituir, dono criado, renovado e removido
só por `dir_fd` fixado na aquisição (identidade divergente na aquisição ou depois falha sem efeito
na trava vítima), remoção do pendente em todo modo (coleta, confirmação e restabelecimento)
reconfere a posse antes de remover, URL tem prazo de 60 segundos e o total restante em cada abertura
e em cada salto de redirecionamento (timeout da operação é o menor dos dois, recalculado por salto;
servidor lento no redirecionamento é FALHA de prazo, nunca espera nova por salto) e a janela de
queda do processo no exchange é nomeada: morto depois do exchange e antes de apagar o temporário,
sobra `.coleta-*.tmp` com o conteúdo antigo ao lado do alvo novo, sem limpeza automática prometida.

Horário de verão (regra instalada, a mesma nos governantes, no método e nos templates): horário
local inexistente no dia da virada roda uma vez só, no primeiro instante válido depois dele,
declarado no relatório/log; horário ambíguo repetido roda uma vez só, na primeira ocorrência, nunca
duas — disparo único por rotina e dia aprovado.

Slug de frente/automação: no máximo 48 caracteres cortando no último hífen dentro do limite; slug
longo sem hífen nos primeiros 48 caracteres tem corte duro em 48, e sufixo de colisão/reserva entra
dentro do limite (base encurtada para caber o sufixo em 48).

**Linguagem fácil:** conferir regra fixa é trabalho de script; julgar
significado é trabalho do agente. Misturar os dois gasta token e gera erro.

**Mecanismo:**

1. Conferência de regra fixa — contar, comparar, conferir número contra a
   fonte, detectar mudança de estado — vira **script**. Julgamento — responder,
   decidir texto, avaliar contexto, triar com leitura completa — continua do
   **agente**.
2. Script coleta e compara; **sem novidade, silêncio para a pessoa**.
   Custo honesto, sem absoluto, sem hook genérico: o modo "executor conferido" só existe com o
   executor agendado `musimax-coleta-diaria` cumprindo os 4 critérios — dispara no horário aprovado
   sem acordar o agente, roda o comando exato aprovado com destinos por parâmetro/config
   (--superficies, --base, --raiz-estado, --log, --fuso ou --config com as cinco chaves
   superficies/base/raiz_estado/log/fuso; corrigir só o superficies.json ou só o local de estado no
   B16 muda o parâmetro correspondente em comando/agendamento/regras/docs e a propagação é testada
   executando o script no destino corrigido; regra única de propagação do B16: corrigir só o local
   de estado move junto todos os destinos aninhados nele (índice, fichas, metodo/, outbox,
   superficies, roteiro, scripts, config, base, log, evidências, automacoes/) que não foram
   corrigidos individualmente no mesmo B16 — destino corrigido individualmente fica onde foi dito e
   vence o aninhamento; corrigir só um destino aninhado não move o local nem os irmãos), código 0
   encerra sem acordar ninguém, código 2 entrega a saída integral do script ao agente como fato
   coletado (falha do próprio executor conta como código 2 com o erro) — e passando no teste de
   disparo manual registrado na pasta de evidências (`auditorias/` com o mecanismo (f) aprovado; sem
   (f), `evidencias/`): arquivo de teste temporário registrado em `superficies.json` só durante o
   teste, disparo sem mudança não acorda, arquivo alterado e novo disparo acorda com a saída,
   entrada e arquivo de teste removidos e base final restabelecida. Sem disparo manual na
   plataforma, o modo não é "conferido": é "executor instalado, conferência pendente até o primeiro
   horário", com log silencioso coleta-disparos.log na pasta de evidências aprovada (todo disparo
   grava data/hora, código e saída, inclusive código 0); em conferência pendente, a rotina de
   despertar musimax-monitoramento-diario roda 10 minutos depois só para ler o log e, achando a
   linha do disparo agendado, registra a evidência de promoção, remove o agendamento de despertar e
   deixa musimax-coleta-diaria como agendamento vigente único do diário (sem linha: continua
   pendente, roda o script, reporta a falha do executor e mantém os dois nomeados com papéis
   distintos). Sem os 4 critérios ou sem teste, a rotina acorda o agente no horário aprovado, ele
   roda o script primeiro e encerra sem mensagem — custo mínimo de um despertar curto, nunca "zero
   tokens" absoluto. O modo vigente, com o motivo, e o canal aprovado (padrão: chat da instalação)
   ficam no índice. A decisão silêncio × reportar
   é pelo **código de saída** do script (0 = sem novidade; 2 = novidade
   ou falha), nunca pelo texto da saída. Protocolo da base: coleta nunca absorve novidade antes do
   relatório (grava só o arquivo pendente ao lado da base); quem reporta confirma depois com
   `--confirmar-base`; quem escreve em monitorado restabelece só o próprio item, arquivo ou URL
   exatamente como está em `arquivos`/`urls`, com `--restabelecer --proprio '<item>'`, e mudança
   externa simultânea continua novidade. Todo disparo loga no fuso aprovado, inclusive erro de
   argumento/config (enumeração única e completa, a mesma do script: cinco casos sem linha de log,
   os mesmos em todo lugar que os cita: (1) nenhum destino de log dado nem extraível (sem --log e
   config ausente/ilegível sem log); (2) --log sem valor (nunca cai para o log da config); (3) log
   em destino sem permissão de escrita ou não regular (log_write_failed); (4) log em destino
   protegido (log_self_referential); (5) lista de protegidos não enumerável por completo —
   superficies ilegível, destino de base/superficies/raiz não extraível (sem
   --superficies/--base/--raiz-estado, item relativo sem raiz, ou config incompleta sem
   base/superficies/raiz) ou ambiguidade de invocação (parâmetro/flag repetido, chave duplicada na
   config, argumento desconhecido, valor ausente) — (log_protected_unenumerable); nos casos (4) e
   (5) o protegido fica intacto e nenhuma linha é escrita em lugar nenhum; em todos os cinco, a
   saída FALHA código 2 é a evidência, e o destino do log é validado contra os protegidos antes de
   qualquer efeito (trava, pendente ou base)), com trava de concorrência ao lado da base e
   temporário único. Destinos script/config/base/log/evidências são nomeados e corrigíveis um a um e
   o fuso aprovado entra pelo --fuso/config (B3); a config é criada na instalação com valores
   absolutos. Teste do executor é negativo (espera declarada sem acordar ninguém) e positivo (acorda
   com a saída), com timeout; promoção tardia vale ao achar a linha do log. Cobertura exata e
   fechada, a mesma do passo 4.6, do índice e do como-funciona-junto: em "arquivos", os 4
   governantes da raiz (absoluto), INDICE.md, cada ficha criada, outbox.md, coerencia/ROTEIRO.md, os
   4 docs de metodo/, cada Detail File criado (absoluto), cada `automacoes/<slug>/CONFIG.md`,
   scripts/coleta_estado.py, scripts/coleta-config.json, o próprio superficies.json e o arquivo
   local de cada superfície registrada (item de mecanismo rejeitado/caído sai da lista); em "urls",
   só URL pública registrada, sem credencial/token e com host público; fora sempre: auditorias/,
   evidencias/, base, pendente, trava, log e backup (única exceção temporária: arquivo de teste do
   executor, só durante o teste, removido ao fim); login/JavaScript e agendamentos não são coletados
   pelo script; superfície nunca registrada não é monitorada. Config ou superficies vazio/incompleto
   é FALHA código 2, nunca silêncio: os cinco destinos (superficies/base/raiz_estado/log/fuso) são
   explícitos — com --config, as cinco chaves na config completa (parâmetro só vence o valor de
   chave presente, nunca completa config incompleta); sem --config, os cinco parâmetros —, sem
   destino padrão silencioso, sem log omitido e sem fuso local presumido. SEM FUSO GOVERNANTE (B3
   não legível e sem resposta, B3 não aprovado em aprovação parcial, ou fuso respondido que não é
   IANA válido, citado como pendente): a chave fuso da config recebe exatamente o valor literal "não
   informado"; o script aceita esse valor, coleta, confirma e restabelece normalmente e carimba o
   log com a leitura do relógio local sem deslocamento, rotulada tz=not-informed — nunca UTC, nunca
   IANA presumido, nunca FALHA permanente por esse ramo; a base provisória e a base final com teste
   de silêncio rodam na mesma ordem; nenhuma rotina A8 é agendada (nem executor, nem despertar, nem
   mensal) e automação cuja cadência depende desse fuso também não (instrução na CONFIG.md,
   pendência declarada; cadência manual não muda): monitoramento fica "script executável, rotina
   pendente de fuso" e mensal fica "roteiro criado, agendamento pendente de fuso", declarados no
   índice, na ficha de instalação e no relatório. Quando a pessoa informar um fuso IANA válido
   depois, sem novo bloco: trocar o valor na config e em todas as menções, criar as rotinas
   aprovadas nos horários/canal aprovados com o teste de executor do passo 5, restabelecer só os
   itens próprios escritos e registrar o delta.
3. Script nunca decide significado: novidade, divergência ou falha **chega
   ao agente** com o fato coletado (pelo executor conferido, se houver;
   senão, na rodada do horário aprovado), no canal aprovado (padrão:
   chat da instalação, corrigível no bloco, nunca perguntado à parte).
   Depois de reportar e registrar o delta próprio nas fichas
   monitoradas, a rotina restabelece a linha de base antes de encerrar
   (confirmar com `--confirmar-base` depois do relatório e coletar de novo esperando código 0,
   evidência na pasta de evidências
   (`auditorias/` com (f); sem (f), `evidencias/` — arquivo não monitorado) — mudança do próprio
   agente
   nunca acorda a pessoa como novidade. A mesma regra vale para
   qualquer escrita em arquivo monitorado, em qualquer ciclo.
4. **Falha de leitura do script é novidade**, nunca vira "tudo bem" por
   omissão. Fonte que não abriu é um fato a reportar, não um zero disfarçado.
5. O agente audita os scripts na auditoria mensal de coerência (dia 1º às
   13h, roteiro em `~/workspace/musimax-estado/coerencia/ROTEIRO.md`): se o
   formato da fonte mudou, o script é corrigido, testado (mudança detectada,
   sem mudança silêncio, falha vira novidade) — e a correção vira regra
   registrada (seção 5, se o mecanismo (d) foi aprovado). Sem o mecanismo
   (h) aprovado, não há revisão periódica de scripts: com coleta diária
   aprovada, a revisão acontece só quando o script der FALHA ou o formato
   da fonte mudar, registrada na pasta de evidências; sem coleta também,
   não há script nem revisão — consequência declarada no bloco, antes da
   aprovação.
6. Superfície nova (página, perfil, publicação, repositório, arquivo local)
   entra no roteiro de coerência e na coleta **no mesmo ciclo** em que é
   criada: arquivo local dela em `"arquivos"` do `superficies.json` (junto
   das fichas; `auditorias/`, `evidencias/`, base, pendente, trava e log nunca entram), URL pública
   em `"urls"`, só-login só
   no roteiro. Sem (h), entra só na coleta, sem roteiro.
7. URL pública é coletada de verdade: o script baixa o corpo sem credencial e
   assina status/tamanho/hash, então mudança externa chega ao agente no
   monitoramento diário (pelo executor conferido ou na rodada do horário). URL com credencial
   embutida, token/segredo na query/fragmento/caminho (path) ou host privado/local é rejeitada pelo
   script como FALHA código 2, sem baixar nada e sem imprimir a credencial; config declarada
   incompleta é FALHA código 2 mesmo que parâmetros completassem os destinos (regra única: prompt
   A7, script, aqui e guia; parâmetro só vence valor de chave presente em config completa), e
   configuração ou linha de base estruturalmente errada também é FALHA código 2 — o script não sai
   com nenhum outro código. Limite declarado: comentário/número atrás de login
   ou renderizado por JavaScript o script não coleta — fica no roteiro como
   não coletável automaticamente, para leitura do agente na auditoria mensal
   (sem acesso: declarado não lido, nunca "coerente"). Página muito dinâmica
   pode gerar novidade frequente por byte sem significado; quem julga é o
   agente, quando chamado.

*Exemplo fictício:* um script confere todo dia a página pública de preços do
estúdio (URL registrada, download sem credencial, hash do corpo). Sem mudança
= silêncio para a Marina. Página editada ou fora do ar = o fato chega ao agente no canal aprovado,
que lê a
página, confere o preço contra a fonte de verdade e decide a correção com
Marina. O perfil do estúdio, que só abre com login, não entra na coleta: fica
no roteiro de coerência e é lido na auditoria mensal.

---

RAMO SEM PYTHON/SHELL (nomeado e condicionado): só existe se o mecanismo (c) estiver vigente — o que
exige (a) vigente; (c) rejeitado, ou caído porque (a) foi rejeitado, o ramo não se aplica: nenhum
script, config ou `superficies.json` é instalado por este ramo, nenhuma rotina diária de leitura é
criada e nenhuma pendência de Python/shell é declarada. Com (c) vigente e sem interpretador
`python3` ou sem shell/executor capaz de rodar o comando exato aprovado, script, config e
`superficies.json` são instalados e o comando fica registrado, mas coleta, linha de base, teste de
silêncio e teste de executor NÃO são executados nem prometidos; a pendência é nomeada só em destinos
existentes nesse ramo (índice, ficha de instalação, MEMORY, AGENTS e relatório — sem (a) não há
índice nem ficha, e sem (a) o (c) caiu, logo o ramo nem abre). Novidade sem base não se promete: sem
linha de base executada, a rotina diária de despertar, com fuso e canal aprovados, lê as superfícies
registradas e compara só contra o último registro manual de referência gravado na ficha de
instalação e no índice (superfícies lidas, data/hora e fato observado); na primeira leitura, sem
referência anterior, grava essa referência e reporta "referência manual inicial registrada —
novidade anterior não aferível", sem alegar novidade nem silêncio; nas seguintes, só reporta
diferença contra essa referência ou falha de leitura, atualizando a referência depois de reportar;
sem destino gravável para a referência, reporta o estado lido a cada rodada declarando novidade não
detectável — nunca silêncio como se fosse `SEM_NOVIDADE`. O auditor confere a pendência nomeada, a
referência manual e a ausência de evidência falsa, sem reprovar pela execução ausente; quando houver
Python/shell, a linha de base final e o teste de silêncio rodam antes de qualquer alegação de
silêncio.

## 4. Registro antes da entrega

**Linguagem fácil:** nenhuma entrega é declarada pronta antes de a mudança
estar gravada na ficha da frente. Entrega sem registro é reprovação, mesmo se
o produto estiver certo — porque o próximo agente (ou você, daqui a um mês)
não tem como saber o que foi feito, por quê e o que ficou pendente.

**Mecanismo:** antes de declarar pronto, o agente grava um **delta** (registro
curto da mudança) na ficha da frente afetada, contendo o que se aplica:

- o que foi criado/alterado de fato, e como;
- decisões tomadas (suas e do agente) e alternativas descartadas;
- números-fonte e onde conferir; fonte primária usada;
- erros e incidentes no caminho, e a regra que nasceu deles (seção 5; sem o mecanismo (d), a
  correção aplicada no caso, sem regra nova);
- auditoria feita e resultado (seção 6, se o mecanismo (f) foi aprovado), testes e cobertura;
- estado antes × depois; o que foi preservado;
- pendências declaradas, com dono e próxima ação;
- como desfazer, se for reversível.

Item que não se aplica se marca **"não se aplica"** — nunca omissão silenciosa. Registro em ficha
monitorada termina com a linha de base da coleta restabelecida (seção 3), para o registro do próprio
agente não virar novidade no dia seguinte.
Instrução efêmera sem mudança de estado não gera registro; correção pequena
gera delta curto; atividade média/grande, decisão nova, efeito externo,
bloqueio ou mudança de próxima ação geram delta completo no mesmo ciclo.

*Exemplo fictício:* o agente atualiza o horário do estúdio no site e na rede
social. Antes de dizer "pronto", grava na ficha "atendimento": horário novo,
onde foi alterado, leitura de volta feita nos dois lugares, pendência "cartão
impresso na porta continua com horário antigo — Marina decide reimprimir".

---

## 5. Erro vira regra registrada

**Linguagem fácil:** corrigir o caso da vez não basta. Cada erro vira uma regra
escrita no lugar que será consultado **antes** da próxima ação igual — senão o
mesmo erro volta com outro nome.

**Mecanismo:**

- Correção sua vira regra registrada **na hora**, no arquivo do tema (não num
  lugar genérico que ninguém abre), e vale como regra sistêmica para todos os
  casos futuros no mesmo padrão.
- A regra registra o **porquê** em uma ou duas frases: regra sem motivo é
  obedecida até o dia em que parece exagero — e aí é pulada justamente no caso
  em que importava.
- Se a correção colidir com uma trava combinada antes (limite, cadência,
  exceção permanente), o agente sinaliza o conflito **antes** de executar.
- Regra registrada só protege se estiver na base consultada antes da ação.
  Regra que vive num arquivo que ninguém abre antes de agir está mal
  registrada: mover para a ficha da frente é parte da correção.

*Exemplo fictício:* o agente promete "fica pronto hoje" sem conferir a agenda
do estúdio. Marina corrige. Vira regra na ficha de atendimento: "prazo só se
promete depois de ler a agenda do dia; sem leitura, responder 'confirmo em
seguida'". Na próxima semana, qualquer agente lê a ficha antes de responder —
e o erro não se repete.

---

## 6. Auditor separado antes de declarar pronto

**Linguagem fácil:** quem faz não se audita. Tudo que é entregue, alterado,
agendado ou declarado pronto passa por um agente **separado** de quem executou,
antes de você ouvir "pronto".

**Mecanismo:**

- **Leitura de volta do executor não é auditoria.** Conferir o próprio trabalho
  é verificação da execução — necessária, mas não substitui o auditor. Quem
  escreveu o texto lê o que quis dizer; o auditor lê o que está escrito.
- O auditor confere contra **todo o conhecimento acumulado de erros
  anteriores** (as regras da seção 5), não só contra o pedido da vez: fonte e
  contagem conferidas, formatação como o leitor vê, contexto zero para leitor
  novo, texto no seu jeito sem frase feita de IA, coerência de números e
  termos entre superfícies, limite real da plataforma conferido na tela certa,
  nenhum campo fora do escopo alterado.
- **Produto interativo audita por uso físico real**, não por leitura de código
  ou captura de tela: o auditor usa o produto como uma pessoa usaria —
  enumera todas as abas, botões, controles, formulários e fluxos; clica e
  executa cada um; confere resultado esperado × observado, persistência após
  recarregar, caminhos de erro (vazio, errado, cancelar, voltar, trocar de aba
  no meio), largura estreita e larga, erros de console e contagens na tela
  contra o estado real.
- O relatório do auditor traz **cobertura explícita**: o que foi testado
  fisicamente, o que não foi e por quê. Item não testável no ambiente (áudio
  real no seu aparelho, por exemplo) fica declarado **pendente de teste no
  aparelho**, nunca aprovado por presunção.
- **Sem agente separado disponível no momento, o item fica declarado "não
  auditado e pendente de auditoria"** — nunca "pronto auditado". A profundidade
  da auditoria é proporcional ao risco e ao custo, mas a existência dela não é
  opcional: item pequeno audita pequeno; nenhum item audita zero.
- Rejeitar (f) na calibração: esta seção é marcada "não instalado por rejeição na calibração" na
  cópia e vale o mapa completo de remoção do A1: sai a regra 13; regra 2 vira leitura de volta do
  executor declarada autochecagem; regra 12 perde só "auditor" da lista de portões; regra 14 (e)
  fica inteira sem a frase final do auditor; regra 16 (b) fica inteira com trava 2 como autochecagem
  e risco alto com aprovação expressa da pessoa do ato exato — (b)/(e) não quebram em silêncio; a
  pasta vira evidencias/.
- Achou erro: corrige, **reaudita** o ponto corrigido e registra a regra nova
  no mesmo ciclo (seção 5, se (d) aprovado). O checklist do auditor é
  derivado das tabelas de aprovados: só cobra mecanismo aprovado;
  rejeitado/caído é conferido como ausente, e registro reduzido sem o
  mecanismo (a) é auditado como reduzido, sem cobrar ficha/índice/
  superfícies/roteiro que caíram por dependência.

*Exemplo fictício:* o agente monta uma página de agendamento do estúdio. O
auditor separado abre a página, clica em cada botão, agenda um horário de
teste, cancela, tenta agendar com campo vazio, recarrega e confere se o
agendamento persistiu, testa no celular estreito — e reporta: "testados 6/6
fluxos; pagamento real não testado, pendente do aparelho da Marina".

---

## 7. Outbox antes de efeito externo

**Linguagem fácil:** publicar, responder, candidatar, enviar — efeito externo
que não pode duplicar nem sumir primeiro é **anotado como intenção**, depois
executado, depois confirmado. Se cair no meio, ninguém repete no escuro.

**Mecanismo:**

1. **Antes do efeito:** registrar a intenção com uma **chave de
   idempotência** única, por algoritmo exato com normalização canônica:
   uma só serialização, a mesma em AGENTS, OUTBOX e aqui: `acao` e o
   alvo quando ele é nome livre são normalizados antes (NFC, casefold,
   acentos removidos via NFD sem marcas combinantes, espaços colapsados
   e aparados); alvo que é identificador estável (URL, @perfil, e-mail,
   id) não é fundido — preserva acento, pontuação e caixa, só
   esquema/host de URL em minúsculas e pontas aparadas; alvo canônico é
   esse identificador preservado ou, sem identificador, o nome
   normalizado, nunca os dois tratamentos ao mesmo tempo — a forma
   original legível fica ao lado, fora da chave —, e serializa-se o objeto
   `{"acao": <ação normalizada>, "alvo": <alvo canônico>, "conteudo_sha256":
   <sha256 hex do conteúdo exato aprovado, bytes UTF-8, sem aparar —
   conteúdo não é normalizado>, "discriminador": <ocorrência ou "unico">,
   "frente": <slug>}` em JSON com chaves
   ordenadas, separadores `,` e `:`, UTF-8 sem escapar acento; a chave é
   o sha256 hex completo dessa serialização. A mesma intenção registrada
   duas vezes — mesmo com caixa, acento ou espaço diferentes em ação ou
   alvo-nome-livre — gera a mesma chave e é a mesma intenção, não dois
   envios; quem encontra a chave lê o estado dela e segue a recuperação,
   não executa de novo. Repetição legítima só com discriminador novo na
   chave (ocorrência/data/edição/id em texto exato aparado; sem
   repetição, "unico"; janela aprovada registrada, vencida, gera o
   discriminador da janela) — sem discriminador novo, mesma intenção
   para sempre. Célula de tabela escapa, nesta ordem: barra invertida como `\\`, barra vertical como
   `\|`, crase como `` \` ``, colchetes como `\[` e `\]`, parênteses sempre como `\(` e `\)` (sem
   julgamento de se formariam link), exclamação sempre como `\!` e ênfase literal como `\*`, `\_` e
   `\~` (dado literal em célula nunca vira link, imagem nem ênfase), quebra de linha como `<br>` e
   `<`, `>` e `&` como entidade (`&lt;`, `&gt;`, `&amp;`) quando não é HTML pretendido, com a
   contagem de colunas conferida na leitura de volta.
   Trava e heartbeat: `dono.txt` guarda as sete linhas fechadas `executor=`, `chave=`,
   `versao_esperada=`, `criado_em=`, `heartbeat=`, `prazo=`, `token=`; quem renova é o executor dono
   da
   trava, reescrevendo `dono.txt` a cada no máximo 2 minutos enquanto a
   reivindicação/transição durar e antes de cada escrita no outbox;
   heartbeat com menos de 5 minutos é trava viva (esperar e reler, nunca
   recuperar); entre 5 e 15 minutos é janela de espera (reler a cada
   minuto, nunca recuperar; se renovar, volta a viva); só com heartbeat
   vencido há mais de 15 minutos, sem renovação em toda a janela, a
   trava é órfã recuperável; sem linha identificável, nenhuma versão é
   inventada.
   *Exemplo fictício conferível:* frente `atendimento`, ação
   `responder comentário`, alvo `perfil do estúdio`, conteúdo exato
   `texto exato aprovado` (sha256 do conteúdo:
   `cd31c9b750bcbf673af2931713c289f1d8fe0c3e43c65b438d4b746a7f4be687`)
   normaliza ação/alvo para `responder comentario` / `perfil do estudio`
   e serializa exatamente como
   `{"acao":"responder comentario","alvo":"perfil do
   estudio","conteudo_sha256":"cd31c9b750bcbf673af2931713c289f1d8fe0c3e43c65b438d4b746a7f4be687","discriminador":"unico","frente":"atendimento"}`
   e a chave (sha256 dessa serialização) é
   `369c9b4c561bd692b8f072884ef08aba517db50e946b204a785b60a256b20429`.
2. **Reivindicar com exclusividade e executar uma única vez:** adquirir
   a trava criando o diretório `outbox.lock/` ao lado do outbox
   (criação de diretório é atômica no mesmo sistema de arquivos; já
   existe = outro executor reivindicando: reler e esperar, nunca
   prosseguir); dentro da trava, reler a tabela, conferir estado e
   versão esperados (sequência fechada: criação PENDENTE v1 dentro da
   trava; reivindicar/confirmar/INCERTO/volta a PENDENTE sempre versão
   anterior +1, sem pular nem reusar), gravar a transição (estado, executor = nome do
   agente + chat/sessão, versão +1, reivindicado em, heartbeat e prazo — o mesmo formato fechado do
   bloco EXECUTANDO abaixo) via
   arquivo temporário renomeado sobre o outbox, reler de volta, soltar
   a trava e só então executar. Trava sem dono/heartbeat legível (sem `dono.txt`, dono ilegível ou
   sem heartbeat) segue critério fechado de mtime+espera, sem roubar trava viva: idade pelo mtime
   mais recente entre a trava e qualquer arquivo dentro dela, mtime no futuro é trava viva; menos de
   5 minutos espera e relê, 5–15 é janela de espera relendo a cada minuto, e só com mais de 15
   minutos e duas leituras separadas por pelo menos 2 minutos com mtime e conteúdo interno
   inalterados ela é órfã recuperável; depois da renomeação, dono/heartbeat fresco ou mtime mudado
   significa trava viva — não transicionar nem executar, restaurar a trava se o lugar estiver livre
   ou manter a renomeada como evidência registrada e esperar a vigente. Trava órfã não é removida no
   escuro: trava órfã reivindicada com reserva atômica do nome de recuperação (criação exclusiva do
   diretório `outbox.lock.recuperacao-<AAAAMMDDTHHMMSS>-<executor-sanitizado>-<sufixo>/`, nome
   ocupado ganha `-2`, `-3` com criação exclusiva nova, nunca conferir livre e depois renomear) e
   renomeação de `outbox.lock/` para dentro da reserva como `trava/`, dono lido em `trava/dono.txt`,
   superfície real conferida, transição gravada (INCERTO se não der para saber, CONFIRMADO/PENDENTE
   pela evidência) com executor de recuperação e versão anterior +1, leitura de volta e só então
   remoção da reserva de recuperação inteira; Exclusão durante toda a recuperação (a mesma em
   OUTBOX, AGENTS regra 15, método, guia, README e INDICE): executor normal, antes de criar
   `outbox.lock/` e de novo logo depois de criar, confere se existe qualquer
   `outbox.lock.recuperacao-*/`; havendo reserva viva, espera e relê, nunca transiciona — se criou a
   trava na janela, remove a própria trava (só com token de posse conferido) sem transicionar e
   espera. Imediatamente antes do rename/escrita de qualquer transição, o executor normal reconfere
   reserva de recuperação, token da própria trava e versão esperada da linha — retomado depois de
   pausa maior que 15 minutos, essa reconferência é obrigatória antes de transicionar, sem exceção:
   divergiu qualquer um, não transiciona, solta só a própria trava com token conferido, relê e
   espera. A reserva tem dono próprio: quem a cria grava nela `dono.txt` no formato fechado exato do
   dono, sete linhas nesta ordem: `executor=`, `chave=`, `versao_esperada=`, `criado_em=`,
   `heartbeat=`, `prazo=`, `token=` (o mesmo formato da trava, sem linha extra, faltante ou
   duplicada), renova o heartbeat a cada no máximo 2 minutos e declara `prazo=` (padrão:
   `criado_em=` + 30 minutos; maior só o registrado na ficha/CONFIG, e `prazo=` nunca muda na
   renovação); reserva sem dono legível segue idade por mtime nas mesmas janelas de 5/15 minutos da
   trava. Só o recuperador que criou a reserva renomeia a trava órfã, reconferindo
   dono/heartbeat/mtime imediatamente antes da renomeação; segundo recuperador nunca renomeia trava
   viva nem reserva viva alheia, espera. Se a renomeação falhar (trava sumiu, mudou ou voltou a
   viva), o recuperador remove a própria reserva vazia — só ela, com token conferido e sem `trava/`
   dentro — antes de esperar, para reserva vazia nunca virar deadlock; reserva com `trava/` dentro
   nunca é removida nessa limpeza. Fonte da reserva, sem inventar chave/versão/sufixo: a reserva
   nasce sempre no formato fechado de sete linhas, mas com fonte nomeada quando a linha ainda não é
   identificável — dono da trava ilegível/ausente, nenhuma linha em EXECUTANDO ou mais de uma linha
   em EXECUTANDO. Nesses casos o recuperador gera o token, deriva a chave provisória como o sha256
   hex de `musimax-reserva-provisoria` + token (64 hex, formato fechado válido, nunca chave de linha
   inventada), grava `versao_esperada=0` — o zero nomeado de antes da v1, nenhuma linha identificada
   ainda, nunca versão de linha presumida — e o sufixo do nome sai dessa chave provisória + executor
   + data/hora, pela mesma fórmula. Identificada a linha dentro da trava renomeada, o recuperador
   atualiza, com token conferido, só as linhas `chave=` e `versao_esperada=` do dono da reserva para
   a chave e a versão reais da linha, antes de transicionar — as duas linhas juntas, atomicamente
   (arquivo temporário na mesma pasta da reserva + rename, nunca estado intermediário com chave real
   e versao_esperada=0 nem o inverso); com mais de uma linha em EXECUTANDO, a reserva fica
   provisória (versao_esperada=0) até cada linha ser identificada, e a cada linha identificada o par
   chave=/versao_esperada= é atualizado atomicamente para ela antes da transição dela, uma por vez,
   sem chave única inventada para o conjunto e sem reusar a versão da linha anterior; sem linha
   identificável, a provisória permanece até o registro na ficha e no índice e a limpeza. Linha já
   identificável antes da reserva usa a chave/versão reais desde o nascimento. Múltiplas reservas
   abandonadas coexistindo: ordem escrita uma por vez, da mais antiga para a mais nova por
   `criado_em=` do dono ou, sem dono legível, por mtime (empate: nome em ordem lexicográfica); cada
   uma segue a ordem composta inteira na própria reserva do recuperador, nunca duas reservas
   abandonadas renomeadas para dentro da mesma reserva, e a seguinte só começa depois de a anterior
   transicionar/registrar e limpar. Corrida renomear trava/reserva que voltou viva, em todo ramo
   (trava simples, reserva abandonada, aninhada): depois de cada renomeação, reconferir
   dono/heartbeat/mtime dentro do destino renomeado (`trava/`, `reserva-anterior/`,
   `reserva-anterior/reserva-anterior/trava/`); aparecendo dono/heartbeat fresco (menos de 5
   minutos) ou mtime mudado desde a observação, era viva — não transicionar nem executar, restaurar
   renomeando de volta ao nome original se ele estiver ausente (`trava/` para `outbox.lock/`,
   `reserva-anterior/` para o nome original da reserva) e remover só a própria reserva vazia; nome
   original ocupado por outra trava/reserva viva: manter o renomeado como evidência dentro da
   própria reserva, registrar na ficha e no índice e esperar — nunca duas reivindicações ao mesmo
   tempo nem remoção de dono fresco. Reserva abandonada (heartbeat vencido há mais de 15 minutos e
   prazo vencido, sem renovação na janela, ou mtime equivalente sem dono legível) é recuperável pelo
   segundo recuperador sob a mesma exclusão: ele cria a própria reserva por criação exclusiva e
   segue a ordem composta escrita do crash duplo (reserva abandonada e trava nova órfã do primeiro
   recuperador coexistindo): primeiro renomeia a `outbox.lock/` órfã vigente para dentro da própria
   reserva como `trava/`, depois renomeia a reserva abandonada para dentro da própria como
   `reserva-anterior/`, e só então adquire a trava nova própria e transiciona sob ela; sem trava
   vigente, renomeia só a reserva abandonada como `reserva-anterior/` e trata
   `reserva-anterior/trava/` (se houver) como a trava órfã antes de adquirir a trava nova; sem
   reserva abandonada, vale a ordem simples da trava órfã para `trava/`. Reserva aninhada: se a
   reserva abandonada já contém `reserva-anterior/` (crash do segundo recuperador), o terceiro
   recuperador repete a mesma ordem composta — trava vigente órfã para `trava/` da própria reserva,
   reserva abandonada do segundo para `reserva-anterior/` da própria — e o caminho nomeado da trava
   mais antiga é `reserva-anterior/reserva-anterior/trava/`; nenhum nível intermediário é achatado
   nem apagado antes de conferir, e a limpeza remove a reserva própria inteira, com as aninhadas, só
   depois da transição gravada e relida ou do registro na ficha e no índice; quem limpa a evidência
   é esse recuperador (segundo ou terceiro), depois da transição gravada e relida ou, sem linha
   identificável, depois de registrar o achado na ficha e no índice — sem conseguir conferir, mantém
   a reserva como evidência com pendência nomeada, nunca apaga no escuro. Logo após renomear a trava
   órfã, o recuperador adquire uma trava nova `outbox.lock/` com dono=recuperador, token único e
   heartbeat fresco — se a criação falhar porque outro executor ocupou a janela, espera essa trava
   sair e tenta de novo, nunca transiciona sem a trava nova. Dono inicial da trava e da reserva
   nasce por criação exclusiva (O_EXCL|O_NOFOLLOW) dentro do diretório recém-criado: `dono.txt` já
   presente ali é plantado/corrida (hardlink para protegido incluído), nunca truncado nem escrito
   através — a aquisição aborta declarada, mantém a evidência como pendência nomeada e o token só
   existe depois de o `dono.txt` existir e ser relido; dono ilegível nunca vira dono por
   truncamento. Posse da trava é por token único no `dono.txt`: renovar heartbeat e soltar a trava
   só com token e identidade do diretório conferidos contra os da aquisição, soltando na ordem
   escrita (reconferir token e identidade do diretório, remover `dono.txt` só com a identidade da
   aquisição, reconferir o diretório e só então removê-lo); nunca escrever `dono.txt` alheio nem
   remover trava alheia — token divergente é parar e declarar, sem tocar. Isenção escrita do dono da
   reserva: `dono.txt` da reserva e da trava recuperada não é superfície monitorada nem protegida
   contra a própria recuperação — renomear trava/reserva e remover a reserva inteira depois da
   transição conferida não viola pasta protegida nem autorreferência; a isenção não cobre `dono.txt`
   de reserva ou trava viva alheia, que nunca é escrito, renomeado nem removido. Reserva e trava
   nova ficam de pé durante conferir a superfície real, reler a versão da linha imediatamente antes
   da escrita, gravar a transição e reler de volta; só então remove a reserva inteira e por último
   solta a trava nova. Transição de recuperação sem trava nova adquirida é proibida, e nenhum
   recuperador sobrescreve transição feita sob a trava nova de outro. a linha INCERTO fica até
   decisão da pessoa ou evidência que resolva, sem travar as outras linhas. A trava normal grava
   dono.txt nas sete linhas fechadas (`executor=`, `chave=`, `versao_esperada=`, `criado_em=`,
   `heartbeat=`, `prazo=`, `token=`), por criação exclusiva dentro do diretório recém-criado. Onde a
   plataforma não garante a
   atomicidade da trava, a promessa reduz por escrito no índice:
   executor único designado, reivindicação paralela proibida —
   Markdown sozinho não garante exclusividade simultânea.
3. **Depois do efeito:** confirmar o registro com a evidência (link, recibo,
   leitura de volta da superfície real), pela mesma trava e com a
   versão incrementada.
4. **Caiu no meio?** A recuperação pergunta à superfície real se o efeito
   aconteceu: sim → confirma sem repetir; não → volta para pendente;
   não-sei → vira **INCERTO visível**, aguardando decisão sua. Nunca repetição
   cega, nunca "tudo bem" por omissão.

*Exemplo fictício:* responder um comentário no perfil do estúdio. Intenção
registrada com chave única → resposta publicada → link confirmado no registro.
Se a conexão cair no meio, o agente relê o perfil: resposta lá = confirma sem
repostar; resposta ausente = tenta de novo; perfil inacessível = INCERTO
declarado para Marina, sem duplicar.

---

**EXECUTANDO sem trava, heartbeat e prazo — formato fechado** (o mesmo em OUTBOX, AGENTS regra 15 e
método seção 7). A linha em `EXECUTANDO` carrega, além de executor e versão: **reivindicado em**,
**heartbeat** e **prazo**, todos em ISO 8601 com deslocamento e nome do fuso aprovado ao lado (ex.:
`2026-01-10T21:00:00-03:00 America/Sao_Paulo`); sem fuso governante, leitura do relógio local sem
deslocamento com `tz=not-informed` ao lado, e a idade é calculada nesse mesmo relógio, declarado.
`dono.txt` da trava e da reserva tem exatamente uma linha por campo, nesta ordem: `executor=`,
`chave=`, `versao_esperada=`, `criado_em=`, `heartbeat=`, `prazo=`, `token=`, com os mesmos formatos
de data/hora. Heartbeat ilegível, sem deslocamento fora do ramo sem fuso, ou no futuro é trava/linha
**viva** por divergência de relógio: esperar e reler, nunca recuperar automaticamente, e a
divergência é declarada; a saída fechada do heartbeat futuro é corrigir o relógio e reler, ou
decisão expressa registrada da pessoa nomeando a trava/linha — sem uma das duas, a pendência fica
nomeada e visível, nunca recuperação por idade presumida nem espera sem saída declarada. Quem
executa o efeito depois de soltar a trava renova o heartbeat da linha adquirindo a trava por
instantes a cada no máximo 2 minutos, ou declara antes de soltar um prazo fechado de efeito longo
(padrão: reivindicado em + 30 minutos; prazo maior só o registrado na ficha/CONFIG da frente) — sem
renovação e sem prazo declarado, vale o padrão de 30 minutos. Linha em `EXECUTANDO` encontrada **sem
trava** não fica órfã para sempre: heartbeat com menos de 5 minutos, esperar e reler; entre 5 e 15,
janela de espera relendo a cada minuto; heartbeat vencido há mais de 15 minutos **e** prazo vencido,
a recuperação roda mesmo sem trava órfã — adquirir a trava (conferindo reserva de recuperação antes
e depois de criar, como na reivindicação normal), reler a linha, conferir a superfície real e
transicionar com versão +1 (efeito presente `CONFIRMADO` com evidência, ausente `PENDENTE`, não deu
para saber `INCERTO`), nunca executar de novo a partir da recuperação. Prazo ainda não vencido com
heartbeat velho: esperar até o prazo, porque o executor pode estar numa chamada longa declarada.
Linha legada sem heartbeat/prazo legível: idade pelo mtime do arquivo do outbox, mesmas janelas de
5/15 minutos e duas leituras separadas por pelo menos 2 minutos inalteradas antes de recuperar. Nome
da trava de recuperação, sanitizado e único:
`outbox.lock.recuperacao-<AAAAMMDDTHHMMSS>-<executor-sanitizado>-<sufixo>/`, onde a data/hora é a do
fuso aprovado (sem fuso governante, relógio local declarado), executor-sanitizado é o executor em
Unicode NFC, minúsculas, sem acentos, qualquer sequência fora de `[a-z0-9]` virando um `-`, pontas
aparadas, cortado em 32 caracteres com hífen final do corte removido, vazio virando `executor`, e
sufixo são exatamente os 8 primeiros hex do sha256 de chave+executor+data/hora; o nome é reservado
por criação exclusiva do diretório (mkdir que falha se já existir, inclusive só diferindo na caixa):
nome ocupado acrescenta `-2`, `-3` na ordem, cada tentativa uma criação exclusiva nova — nunca
conferir nome livre e depois renomear (corrida nome livre→renomear), nunca renomear sobre diretório
existente; reservado o nome, `outbox.lock/` é renomeado para dentro dele como `trava/`, o dono fica
em `outbox.lock.recuperacao-.../trava/dono.txt`, restaurar é renomear `trava/` de volta e remover a
reserva vazia, e remover a trava recuperada é remover a reserva inteira. `outbox.lock/` existente
como symlink, arquivo comum ou FIFO não é trava: é pendência nomeada, nunca seguido, removido nem
escrito através; `dono.txt` symlink dentro da trava é dono ilegível, nunca seguido. Formato fechado
do `dono.txt` (trava e reserva, o mesmo): exatamente sete linhas na ordem acima, sem linha extra,
faltante ou duplicada (divergiu = dono ilegível); `chave=` é o sha256 hex de 64 caracteres,
`versao_esperada=` é inteiro decimal sem sinal (0 só na reserva provisória antes de identificar a
linha, o zero nomeado de antes da v1; linha identificada é 1 ou mais), `token=` é hex de 32
caracteres gerado na aquisição, `prazo=` é ISO 8601 no mesmo formato das outras datas (padrão:
`criado_em=` + 30 minutos; maior só o registrado na ficha/CONFIG da frente), e `executor=` escapa,
nesta ordem, barra invertida como `\\`, quebra de linha como `\n`, retorno como `\r` e `=` como `\=`
— quebra de linha ou `=` cru nunca entra no valor, a leitura desfaz o escape e rejeita escape
desconhecido. Renovar heartbeat reescreve só a linha `heartbeat=`, com as outras seis byte a byte
iguais (a versão esperada e o `prazo=` nunca mudam na renovação) e o token conferido antes de
escrever; soltar a trava exige o mesmo token e a identidade do diretório da aquisição. Corte do nome
de recuperação fechado: colisão acrescenta `-2`, `-3` depois do sufixo de 8 hex, sem recortar
executor nem sufixo. Transição gravada preserva symlink e hardlink do outbox: symlink grava no alvo
(temporário na pasta do alvo, rename sobre o alvo, link intacto); hardlink grava no mesmo inode a
partir do temporário conferido, com fsync, nunca rename sobre o link — nesse ramo a troca não é
rename atômico, limite declarado.

## 8. Exceções permanentes

**Linguagem fácil:** autonomia tem cerca. Dentro dela o agente executa sem
pedir; na cerca, para e a decisão é sua — sempre, nem por efeito colateral de
outra tarefa.

**As exceções permanentes aprovadas** — no padrão, estas 6, cada uma
corrigível com texto da pessoa ou rejeitável pelo número no bloco único
(item A2); a lista final aprovada, renumerada e com a contagem dela, é o
único texto vigente, idêntico em todos os arquivos governantes (SOUL,
IDENTITY, MEMORY, AGENTS, índice, cada ficha, outbox, Detail Files e os
4 docs de `metodo/`), sem remissão no lugar do texto. Divergência de
número ou texto entre arquivos é defeito; exceção rejeitada só aparece
na tabela de exceções aprovadas, nunca como regra vigente:

‹EXCECOES_APROVADAS› (padrão sem correção: (1) gastar qualquer valor; (2) comercial, proposta ou
sensível; (3) excluir ou cancelar; (4) falar por você fora do texto aprovado; (5) tornar público o
que é privado; (6) reescrever histórico — instrução de preenchimento, não texto instalado: na
instalação esta parentética inteira sai sempre, aprovada, corrigida ou rejeitada qualquer exceção;
fica só a lista final renumerada com a contagem dela, e exceção rejeitada/corrigida nunca sobrevive
aqui nem como exemplo).

Adicionais aprovadas: ‹EXCECOES_ADICIONAIS› ("nenhuma adicional" só com A2 aprovado e B18 aprovado
em branco (sem A2 ou B18 não aprovado: seção pendente nomeada, nunca essa frase),
escrito assim junto da lista em todos os arquivos governantes — na cópia
instalada estes placeholders são preenchidos com o aprovado, nunca
copiados crus). Pastas protegidas: ‹PASTAS_PROTEGIDAS› ("nenhuma declarada" só com
A6/B16 aprovado em branco (não aprovado: seção pendente nomeada,
nunca essa frase), escrito assim nos mesmos arquivos; não mudam a
contagem das exceções).

**Precedência na fusão e depois dela.** Quando regra existente da pessoa
conflita com o método ou com as exceções aprovadas, governa nesta ordem:
(1) exceções aprovadas e pastas protegidas — regra existente que
autorize o que uma exceção reserva fica suspensa e citada na ficha de
instalação (sem o mecanismo (a), na MEMORY, junto das tabelas),
nunca aplicada nem apagada em silêncio; (2) correção/rejeição expressa
da pessoa no bloco, com o mesmo registro de suspensão; (3) fato/regra da
pessoa, que vence o template — inclusive contra padrão aceito por
silêncio: silêncio no bloco não revoga regra existente contrária, o
plano de fusão declara o desfecho determinado de cada conflito e o
"aprovado" aprova esse desfecho; conflito omitido do plano nunca é
resolvido contra a regra da pessoa em silêncio; (4) template/método,
que só preenche lacuna; (5) conflito entre regras existentes ou
ambíguo: vale a mais restritiva quanto a gasto, efeito externo,
exclusão e publicação até a pessoa decidir, com o conflito registrado
na ficha de instalação (sem (a), na MEMORY). O auditor confere essa
coerência governante: nenhuma regra vigente contradiz exceção aprovada,
pasta protegida ou correção do bloco.

Fora das exceções, a regra é o inverso: **autorizado = executar**, com
progressão real da etapa, sem confirmação desnecessária. Confirmação demais é
tão defeito quanto autonomia demais: cada pergunta que o agente faz sobre algo
já decidido cobra o seu tempo e treina você a aprovar sem ler. Pergunta boa é
só a que só você pode responder — e ela vem uma vez, registrada a resposta para
nunca reperguntar.

---

## 9. Instalação: 2 comandos, bloco único, mecanismos criados de verdade

**Linguagem fácil:** instalar não é interrogatório nem promessa. São
**exatamente 2 comandos da pessoa**: (1) colar o prompt do README — junto
com o prompt/documento de uma automação, se quiser uma de pé — e (2)
responder uma vez ao bloco único. Depois do "aprovado", quem trabalha é o
agente, e cada mecanismo prometido ganha um destino criado e conferido.

**Mecanismo, na ordem do prompt:**

1. **Ler antes de propor.** O agente lê o repositório inteiro **e os
   arquivos atuais da pessoa** (`~/SOUL.md`, `~/IDENTITY.md`, `~/MEMORY.md`,
   `~/AGENTS.md`, mais documento anexado) antes de qualquer proposta. Plano
   de fusão proposto sem ter lido o que já existe é defeito.
2. **Um bloco único numerado, numa mensagem só**, em três partes: **A —
   padrões** (A1–A11, cada um com "se não responder, uso X": mecanismos
   do método enumerados de (a) a (i), cada um corrigível com texto da
   pessoa ou rejeitável pela letra, com a consequência e as quedas por
   dependência declaradas antes da aprovação; as 6 exceções padrão,
   cada uma corrigível ou rejeitável pelo número; idioma/tom,
   nome/papel/áreas, autonomia e frase de parada, pastas protegidas,
   fontes de verdade com destino nomeado, as duas rotinas (diária no
   horário aprovado — padrão 21h — coletando arquivo monitorado + URL
   pública, com o limite do que está atrás de login declarado, o canal
   padrão — chat da instalação — e o modo de custo declarado: executor
   `musimax-coleta-diaria` conferido pelos 4 critérios e teste, ou
   despertar curto; mensal de coerência no dia/horário aprovados —
   padrão dia 1º 13h — com roteiro), estilo, jeito de
   aprender/decidir, automação); **B — dados** (B1–B18: nome/chamado/
   pronomes/idade, agente, cidade/fuso, idiomas, situação, formação,
   objetivo, **frentes com objetivo, estado, pendências, onde mora,
   superfícies e regras próprias**, pendências gerais, jeito de
   aprender, estudo, finanças, família/saúde/valores, equipamentos,
   conteúdo público com cadência/aprovação/proibições/estilo,
   pastas/fontes reais, automação com objetivo/fonte/cadência/canal/
   limites, exceções adicionais) — já preenchidos a partir dos
   arquivos existentes/documento anexado, com a fonte marcada,
   perguntando só o que falta, e cada subcampo em branco com destino
   escrito no item (um subcampo respondido nunca preenche o vizinho);
   **C — plano de fusão** baseado na leitura do passo 1 (o que existe,
   o que se preserva, conflitos com o desfecho pela precedência da
   seção 8, backup datado em
   `~/workspace/backup-antes-do-musimax-AAAA-MM-DD/` com `INVENTARIO.md`
   listando os 4 arquivos como existente com tamanho ou "inexistente na
   instalação" — arquivo que não existe não é copiado nem inventado —
   e o inventário/backup/fusão também do estado existente (local atual e aprovado, índice, fichas,
   outbox e trava, superficies.json, roteiro, metodo/, scripts e base, auditorias/evidencias com o
   log, CONFIGs, Detail Files e agendamentos de mesmo nome com definição registrada),
   preservando/mesclando o estado sem duplicar agendamento — agendamento existente de mesmo nome
   segue UMA VERDADE SÓ, campo a campo (horário, fuso, canal, comando/destinos): correção expressa
   no bloco para aquele campo (inclusive destino corrigido no B16, para o comando) vence e o
   agendamento existente de mesmo nome é atualizado no lugar, depois do backup, só nesse campo, para
   o valor expresso; silêncio naquele campo contra definição existente diferente do padrão preserva
   o campo existente como valor governante, registra "padrão não aplicado por agendamento existente
   contrário" na tabela e propaga o existente para arquivos e comando; sem agendamento existente,
   vale o padrão aprovado. Nunca atualizar campo em silêncio nem preservar campo corrigido
   expressamente; comando antigo só sobra vigente no campo preservado por silêncio, e aí ele é o
   governante declarado, não resíduo, e nunca há duplicação; sem poder atualizar campo corrigido
   expressamente, desativa/remove o antigo e cria o aprovado, e sem poder nenhum dos dois a rotina
   não é declarada de pé nesse campo e a pendência exata é declarada).
   Aprovação parcial sem A ("só B", "só B1–B8" ou B/C sem A) não instala template, mecanismo,
   exceção, tabela, destino, rotina, automação nem fusão: o único arquivo de destino é
   ~/workspace/musimax-dados-aprovados.md (criado ou preservado e acrescido de seção datada, com
   backup datado e INVENTARIO.md só dele antes de acrescer, se já existir (inexistente: criado sem
   backup, nada a perder), e nenhum outro arquivo além desse backup; dentro de pasta protegida
   listada no B16 aprovado ou sem escrita possível, nenhum arquivo é escrito e o bloqueio é
   declarado no chat), com os dados B aprovados em prosa, os não aprovados como pendência e
   B17/B18/B16/B15/B8 só registrados; passos de mecanismo/rotina/automação/base/auditor não rodam e
   o relatório sai no chat da instalação declarando "sem A aprovado: nada instalado". A resposta
   única ("aprovado" + correções/dados pelos números) aprova
   padrões, dados e fusão juntos. Continuam exatamente 2 comandos.
3. **Backup conferido, tabelas de aprovados, depois os 4 arquivos.**
   Antes de qualquer escrita — inclusive tabelas, índice, ficha e
   MEMORY —, inventário e backup datado conferido por leitura de
   volta contra o INVENTARIO.md (destino existente só é tocado
   depois de copiado e conferido; a única escrita anterior é o
   próprio backup e o seu INVENTARIO.md). Só depois do backup
   conferido fixam-se e registram-se valores, mecanismos e exceções
   aprovados (rejeitado só existe nas tabelas, com a consequência);
   valor corrigido substitui o padrão em **todas** as ocorrências nos
   arquivos instalados e nos agendamentos — caminho e horário citados
   nos templates/docs são padrões aprovados até a substituição. Os 4 arquivos mesclados e
   preenchidos
   só com resposta, conteúdo anterior, documento anexado e padrões
   aprovados, aplicando a precedência da seção 8 (regra suspensa citada
   na ficha de instalação). Seção opcional sem dado é apagada; exemplo
   fictício sai dos arquivos governantes (em `metodo/`, fica rotulado);
   nenhum placeholder entre chaves duplas não escapado (dado citado escapado ‹‹...›› não é
   placeholder) resta, sem exceção de notação; subcampo parcial com destino fechado (B7 prazo sem
   objetivo registrado sem inventar objetivo; B15 sem conta mantém a seção e as regras respondidas,
   sem superficies/roteiro; pendência B8/B9 sub-subcampo a sub-subcampo sem descrição/dono/data
   inventados; primeira linha da MEMORY sem vírgula resíduo; IDENTITY existente × B2 em branco
   preserva traço/emoji no silêncio e substitui na resposta);
   IDENTITY derivado só de A4/B2/A3/B7/B8; a lista final de exceções,
   as adicionais e as pastas protegidas entram com o mesmo texto em
   todos os arquivos governantes; a regra resumida completa do portão
   fica no AGENTS (regra 16), se o mecanismo foi aprovado, e o SOUL
   manda consultá-la.
4. **Mecanismos aprovados criados nos destinos nomeados** (rejeitado ou
   caído por dependência não ganha destino): ORDEM CANÔNICA DE CONSTRUÇÃO (a mesma no prompt, no
   guia, no método e no manual PT/EN; os rótulos 4.1–4.9 nomeiam subpassos de construção, distintos
   dos mecanismos (a)–(i) do A1, e a execução segue esta ordem literal, nunca a ordem numérica dos
   rótulos): backup datado conferido (parte C) → índice já com as três tabelas do passo 3 (4.1) →
   governantes SOUL/IDENTITY/MEMORY/AGENTS (passo 3) → metodo/ (4.2) → fichas, com a ficha de
   instalação recebendo a cópia das três tabelas (4.3) → Detail Files (4.4) → outbox (4.5) → pasta
   de evidências (4.8) → roteiro (4.9, só com (h)) → script+config criados (preparação do 4.7) →
   superficies.json (4.6) → teste/base provisória (4.7: NOVIDADE código 2 → `--confirmar-base`
   BASE_CONFIRMADA código 0 → coleta SEM_NOVIDADE código 0) → rotinas (passo 5) → automação (passo
   6) → base final (6.5). É a mesma ordem literal na instalação nova (cada destino nasce no seu
   subpasso, índice e ficha já com as tabelas) e na existente (cada destino é mesclado no lugar, no
   mesmo subpasso, tabelas atualizadas no índice em 4.1 e na ficha em 4.3, nunca antes do backup);
   sem o mecanismo (a) não há índice nem ficha e as três tabelas vão para a MEMORY no subpasso dos
   governantes. Tudo que o superficies.json lista já existe quando ele é criado, exceto ficha/CONFIG
   da automação ainda a construir no passo 6: nesse ramo o superficies do 4.6 é cobertura provisória
   declarada não-exata, faltando só ficha/CONFIG/Detail File da automação, e o passo 6 completa a
   cobertura exata do 4.6 antes da base final; sem automação a construir, a cobertura do 4.6 já
   nasce exata. Monitorado ausente na coleta é FALHA e bloqueia a confirmação — por isso nenhum item
   entra no superficies antes de existir. Sem (c): sem superficies/script/teste/base; a automação só
   cria ficha/CONFIG/roteiro no ramo (iii), que exige (a) aprovado e destino fixado, sem sequência
   de base prometida — sem (a) aprovado ou sem destino fixado vale o ramo (ii), registro reduzido
   CONFIG+MEMORY, sem ficha nem roteiro, e sem A11 vale o ramo (i), nada construído; sem (h): sem
   roteiro, e o superficies não lista roteiro. Na base final: havendo escrita monitorada depois da
   provisória (rotinas, automação, registros), coleta NOVIDADE → confirmar → SEM_NOVIDADE; sem
   nenhuma escrita monitorada depois da provisória, a coleta final SEM_NOVIDADE/código 0 declara a
   provisória como final, sem confirmação fingida. A sequência NOVIDADE→BASE_CONFIRMADA→SEM_NOVIDADE
   é alcançável literalmente em todo ramo com (c), com ou sem automação. Na prática: índice em
   `~/workspace/musimax-estado/INDICE.md` (caminho padrão aprovado) com
   as tabelas de aprovados, canal e modo de monitoramento; método
   completo, Agente de Especificação, como-funciona-junto e o guia
   instalação-e-primeira-semana copiados para o local de estado
   aprovado, em `metodo/`, com placeholders preenchidos pelos valores
   aprovados, mecanismo rejeitado marcado como não instalado, links
   ajustados para destinos existentes e exemplos rotulados mantidos;
   uma ficha `frentes/<slug>/ESTADO.md` por frente respondida (subcampo
   a subcampo, com os destinos de branco do B8), mais a ficha
   `instalacao-musimax`; Detail Files pela tabela fechada de Detail Files de slug fixo (trabalho B5,
   formacao B6, objetivos B7 objetivo ou prazo, projetos B8, como-aprende B10 respondido, estudos
   B11, financas B12, familia-saude-valores B13, equipamentos B14, conteudo-publico B15 qualquer
   subcampo mesmo sem conta, automacoes B17; ponteiro na seção da MEMORY e linha na lista final só
   onde o arquivo nasce; B1/B2/B3/B4/B9/B16/B18 não criam arquivo, por regra fechada), abrindo com
   exceções aprovadas e pastas protegidas; slug instalacao-musimax reservado antes das frentes;
   ordem fechada reservado → frentes B8 → automação B17 no mesmo espaço `frentes/<slug>`, colisão
   automação×frente ou com o reservado ganha sufixo -2, -3 com ficha separada; outbox em
   `~/workspace/musimax-estado/outbox.md` com executor, versão, chave
   por serialização exata e trava de reivindicação; superfícies em
   `superficies.json` no formato
   `{"arquivos": [cobertura exata do passo 4.6: governantes, índice, fichas, outbox, roteiro,
   metodo/, Detail Files, CONFIGs, script, config, superficies.json, arquivo local de superfície
   registrada],
   "urls": [URLs públicas sem credencial e com host público]}`
   (superfície só com login não entra em `urls`, entra só no roteiro;
   `auditorias/`, `evidencias/`, base, pendente, trava e log nunca entram, exceto o arquivo de teste
   do
   executor durante o teste); roteiro de coerência em
   `~/workspace/musimax-estado/coerencia/ROTEIRO.md`, derivado das
   superfícies registradas, incluindo a revisão mensal dos scripts;
   script `scripts/coleta_estado.py` copiado e rodado uma vez como teste pelo comando exato aprovado
   com destinos por parâmetro/config (--superficies, --base, --raiz-estado, --log, --fuso ou
   --config com as cinco chaves superficies/base/raiz_estado/log/fuso; corrigir só o
   superficies.json ou só o local de estado no B16 muda o parâmetro correspondente em
   comando/agendamento/regras/docs e a propagação é testada executando o script no destino
   corrigido; regra única de propagação do B16: corrigir só o local de estado move junto todos os
   destinos aninhados nele (índice, fichas, metodo/, outbox, superficies, roteiro, scripts, config,
   base, log, evidências, automacoes/) que não foram corrigidos individualmente no mesmo B16 —
   destino corrigido individualmente fica onde foi dito e vence o aninhamento; corrigir só um
   destino aninhado não move o local nem os irmãos) (primeira execução fecha o procedimento: coleta
   sai "NOVIDADE reason=new_item"/código 2 e grava só o pendente — esperado, não falha, e ainda
    não é base nenhuma; depois `--confirmar-base` grava a base
    **provisória** (BASE_CONFIRMADA/código 0) e uma nova coleta chega
    literalmente a SEM_NOVIDADE/código 0; "FALHA" é leitura que não
    aconteceu); pasta de evidências: `auditorias/` com a regra do auditor separado se o mecanismo
    (f) foi aprovado; sem (f), `evidencias/` como destino alternativo nomeado da evidência de
    coleta/teste, sem promessa de auditoria. Sem (a), registro reduzido declarado (tabelas/regras
    suspensas na MEMORY, `metodo/` em `~/workspace/musimax-metodo/`, evidências em
    `~/workspace/musimax-auditorias/` ou `~/workspace/musimax-evidencias/`, automação com CONFIG.md
    + linha na MEMORY).
   Mecanismo citado sem destino criado não está instalado.
5. **As rotinas aprovadas criadas e conferidas:** monitoramento diário
   `musimax-monitoramento-diario`, todo dia no horário aprovado
   (padrão 21h) no fuso da pessoa, rodando o script primeiro — sem
   novidade e sem falha, silêncio para a pessoa (executor `musimax-coleta-diaria` conferido: o
   agente nem acorda; em conferência pendente, log silencioso coleta-disparos.log na pasta de
   evidências aprovada (todo disparo grava data/hora, código e saída, inclusive código 0); em
   conferência pendente, a rotina de despertar musimax-monitoramento-diario roda 10 minutos depois
   só para ler o log e, achando a linha do disparo agendado, registra a evidência de promoção,
   remove o agendamento de despertar e deixa musimax-coleta-diaria como agendamento vigente único do
   diário (sem linha: continua pendente, roda o script, reporta a falha do executor e mantém os dois
   nomeados com papéis distintos); sem executor: despertar curto sem mensagem, modo e motivo
   registrados no índice);
   com novidade ou falha (código 2), uma mensagem curta no canal
   aprovado (padrão: chat da instalação) com o fato e o resumo do dia
   junto, registro do delta próprio e linha de base restabelecida
   antes de encerrar; e auditoria mensal `musimax-auditoria-coerencia-mensal`,
   no dia/horário aprovados (padrão dia 1º às 13h) no mesmo fuso,
   seguindo o roteiro de coerência — leitura letra por letra das
   superfícies registradas, números contra a fonte, revisão dos
   scripts, registro na pasta de evidências com amostragem declarada, linha
   de base restabelecida após os registros próprios e resumo no canal
   aprovado. A conferência é listar os agendamentos e ler
   nome/horário/fuso/canal de volta. Com fuso governante e sem suporte a agendamento, as instruções
   ficam
   gravadas (`rotina-monitoramento.md` e
   `coerencia/rotina-auditoria-mensal.md`) e a pendência é declarada —
   nunca "de pé" sem evidência. Sem fuso governante, nenhum dos dois
   agendamentos nem executor/despertar é criado e nenhuma instrução
   rotina-*.md é criada nessa instalação — nem se também faltar suporte
   a agendamento: a instrução rotina-*.md só nasce com fuso governante
   e sem suporte a agendamento, a mesma verdade do passo 5 do prompt — e o
   modo declarado é "script executável, rotina pendente de fuso" /
   "roteiro criado, agendamento pendente de fuso", com config
   fuso="não informado" e base/teste de silêncio executados. Rotina de
   mecanismo rejeitado não é criada.
6. **Automação pedida/colada é construída depois do ambiente, com
    registro no mesmo ciclo pelo ramo da tabela fechada do destino
    da automação (completo só com (a) aprovado, destino fixado e
    (c); (iii) completo menos superficies com (a) aprovado e destino fixado, sem (c); reduzido
    CONFIG+MEMORY sem A1, sem (a) ou sem destino
    fixado; nada construído sem A11 ou sem objetivo):** no ramo
    completo, ficha `frentes/<slug>/ESTADO.md`
   (subcampo em branco = padrão do B17; objetivo em branco = nenhuma
   automação), configuração nomeada `automacoes/<slug>/CONFIG.md` e ficha com a mesma lista fechada
   de campos, campo a campo, sem campo a mais nem a menos: objetivo, fonte de dados, cadência, canal
   + destino + acesso, limites, o que nunca fazer, comando/ferramenta, agendamento (nome, modo ou
   pendência declarada), superficies, roteiro, evidência e bloqueio (acesso sem credencial escrita),
   teste em leitura/simulação quando o efeito é
   externo, agendamento `musimax-automacao-<slug>` conferido na lista
   (cadência manual ou plataforma sem agendamento = instrução na
   CONFIG.md e pendência declarada), ficha, CONFIG.md e Detail File de automações (se criado) em
   "arquivos" do `superficies.json` e URL pública dela em "urls"
   (cobertura exata do passo 4.6), entrada no roteiro de coerência,
   linha no índice,
   atualização da memória e outbox antes de efeito real (se o mecanismo do outbox foi aprovado;
   rejeitado, o relatório declara a automação sem proteção anti-duplicação), com evidência
   da primeira execução na ficha. Falta de acesso já conectado ou de
   dado só da pessoa vira bloqueio exato registrado no destino do ramo
   (ficha, índice e memória no completo; CONFIG+MEMORY no reduzido) —
   a automação fica declarada pendente, nunca fingida de pé. Automação
   criada depois da instalação segue o mesmo registro do ramo.
7. **Linha de base final e teste de silêncio (mecanismo de coleta aprovado; rejeitado, "não se
   aplica") — ordem canônica, a mesma
   no prompt, no guia e aqui: a base final vem DEPOIS da última escrita
   nos arquivos monitorados**, incluídas a automação do item 6 e o
   registro do ramo dela. Procedimento fechado, o mesmo do passo 6.5:
   havendo escrita monitorada depois da provisória, coleta
   (novidade esperada, código 2, grava só o pendente, base não
    absorve), reporte/registro, `--confirmar-base` (BASE_CONFIRMADA,
   código 0) e coleta outra vez chegando literalmente a
   SEM_NOVIDADE/código 0; sem nenhuma escrita monitorada depois
   da provisória, a coleta final SEM_NOVIDADE/código 0 declara a
    provisória como final, sem confirmação fingida (não rodar
   `--confirmar-base`), igual ao prompt e ao guia em todo lugar, com as saídas e códigos na pasta de
   evidências (sem fuso governante este item roda igual, com config fuso="não informado" e log sem
   deslocamento) — sem isso, a própria instalação vira "novidade" no dia
   seguinte. Quem escreve em monitorado depois restabelece só o item
   próprio (`--restabelecer --proprio`) e confere com coleta
   SEM_NOVIDADE/código 0. Depois deste item, qualquer escrita
   em arquivo monitorado (correção do auditor, registro final na ficha)
   repete este item antes do relatório; o veredito final do auditor mora
   na pasta de evidências, não monitorada.
8. **Auditor separado confere a instalação** (se o mecanismo (f) foi
   aprovado; rejeitado, o relatório declara "auditoria rejeitada na
   calibração" e a evidência fica em `evidencias/`), com checklist
   derivado das tabelas de aprovados — só cobra mecanismo aprovado,
   rejeitado/caído conferido como ausente, registro reduzido sem (a)
   auditado como reduzido: zero placeholder e links íntegros em **todos** os
   arquivos instalados; nenhum padrão corrigido sobrevivendo; mecanismo
   rejeitado ausente como regra vigente e presente só na tabela, com
   quedas por dependência aplicadas; lista final de exceções,
   adicionais e pastas protegidas idênticas em todos os arquivos
   governantes, sem remissão; dado inventado, gênero não coletado,
   nome/idade em branco sem resíduo, IDENTITY derivado das fontes,
   subcampo em branco com o destino do item; exemplo fictício nenhum
   em arquivo governante e todos os de `metodo/` rotulados; precedência
   aplicada e regra suspensa citada; backup, preservação na fusão,
   destinos existentes, outbox com executor/versão/trava, teste de
   silêncio depois da automação, agendamentos listados contra os
   valores aprovados com canal e modo conferidos, sobrevivência de
   objetivo (B7) e projetos (B8) quando estudo (B11)/conteúdo (B15)
   foram apagados, automação com o registro do ramo da tabela fechada e evidência ou
   bloqueio no destino do ramo. Erro corrige, reaudita, registra na ficha (sem (a), na MEMORY) e na
   pasta de evidências e, se qualquer escrita final tocou arquivo monitorado, repete o item 7 depois
   dela. Sem agente separado, o relatório
   declara "instalação não auditada e pendente de auditoria" — leitura
   de volta do executor não é auditoria. O auditor confere idioma pelo
   critério único do cabeçalho deste documento (lista de exceções
   técnicas item a item, a mesma do prompt e dos arquivos do passo 1) e,
   sem fuso governante, confere config fuso="não informado", script/base/
   teste de silêncio executados, ausência dos agendamentos A8 e pendência
   declarada — nunca cobra agendamento nem aceita UTC/IANA presumido.
9. **Relatório final sem pergunta nova, no canal aprovado (sem A8 aprovado: este chat da instalação,
   nomeado assim)**, incluindo
   mecanismos/exceções rejeitados ou corrigidos e a consequência
   aplicada. Pendências declaradas nomeiam canal sem destino/acesso, pasta protegida igual a
   destino, conexão faltante, permissão de plataforma, aprovação parcial e estado corrompido
   preservado — instalação com pendência nunca é declarada completa. Formatos fechados: tabelas de
   valores/mecanismos/exceções com valor governante e fonte, Detail File com seções fato
   vigente/histórico/pendências/regras/fontes, roteiro com colunas fechadas, CONFIG de automação e
   ficha com a lista fechada de campos: objetivo, fonte de dados, cadência, canal + destino +
   acesso, limites, o que nunca fazer, comando/ferramenta, agendamento (nome, modo ou pendência
   declarada), superficies, roteiro, evidência e bloqueio. Mais de uma automação segue a ordem
   listada/colada, uma bloqueada não bloqueia independentes. A instalação conclui nos 2 comandos;
   correção posterior
   da pessoa é tarefa nova, não um terceiro comando de onboarding.

Contagem honesta: 2 comandos da pessoa, perguntas agrupadas numa mensagem
só (partes A/B/C numeradas), tempo total **estimado** de 30 a 60 minutos, com cerca de
15 de atenção da pessoa na resposta ao bloco — estimativa do autor, sem
medição pública em instalações de terceiros; varia com o tamanho dos
arquivos existentes e com quanto a pessoa escreve no bloco. Cada resposta vira registro;
nada respondido é reperguntado.

---

Aprovação só A ou A+B parcial segue o mapa determinístico do passo 3 do prompt: item B aprovado em
branco usa o destino de branco do próprio item; item B não aprovado nunca usa destino de branco nem
valor presumido — a parte dependente fica como seção pendente nomeada ("Pendente de aprovação —
`B<n>` (`<tema>`): nenhum dado, destino de branco ou valor presumido aplicado") nos arquivos
governantes indicados no mapa, sem placeholder, sem "nenhuma adicional" (B18), sem "nenhuma
declarada" (B16), sem nome inventado (B1/B2), sem seção apagada de B5–B15 não aprovado e sem ficha,
Detail File, automação ou fuso de item não aprovado; o auditor usa a variante pendente desse mapa,
com zero placeholder também nas seções pendentes. Idioma corrigido na resposta não gera pergunta
extra nem frase exata sem aprovação: a frase de parada é a exata escrita pela pessoa, ou o
equivalente literal aprovado pela regra do A3, ou a seção pendente nomeada quando não houver
equivalente inequívoco; o idioma da resposta, sozinho, não corrige o A3.

BORDAS ENUMERADAS — aprovação parcial qualquer subconjunto, rejeição, destinos e escrita (regra
única, a mesma no prompt, no método, no guia, no como-funciona-junto e no critério do auditor;
divergência é defeito). Leitura da resposta única, fechada: "aprovado" sozinho aprova A+B+C
inteiros; correção/rejeição nomeada sem lista de aprovação (ex.: "A1 sem (g)", "A2 sem (3)", "B8:
...") aprova A+B+C com aquela correção/rejeição; lista explícita ("só A3 e A5", "aprovado: A1,
B1–B8", "só B") aprova exatamente os itens listados e nenhum outro — item não listado é NÃO
aprovado, nunca silêncio-padrão; silêncio só vale dentro de item aprovado, subcampo a subcampo. Item
B aprovado não aprova o A correspondente nem cria mecanismo, destino ou rotina dele; item A aprovado
não aprova dado B. Parte C não aprovada: nenhuma fusão nem sobrescrita de arquivo existente —
instala só em destino novo/vazio aprovado e o conflito fica pendência nomeada; C aprovada sem nenhum
A cai no ramo só-B (registro único, nada instalado). Mapa determinístico de A não aprovado, item a
item, qualquer subconjunto: A1 não aprovado = nenhum mecanismo (a)–(i) instalado, só os demais A
aprovados valem nos 4 arquivos; A2 não aprovado = nenhuma exceção padrão vigente (B18 aprovado, se
houver, é a lista inteira, renumerada; sem B18, seção pendente nomeada e nenhum ato irreversível,
gasto ou efeito externo sem decisão expressa no caso); A3 não aprovado = idioma/tom/humor pendentes
(B4 aprovado fixa só o idioma; sem B4, a prosa fica no idioma em que o bloco foi apresentado,
registrado como idioma de apresentação não aprovado, frase de parada pendente); A4 não aprovado = B2
aprovado vale sozinho, sem B2 nome existente é preservado e papel/traços/emoji ficam pendentes, sem
padrão; A5 não aprovado = autonomia e frase de parada pendentes, só leitura e o registro aprovado,
nenhuma rotina ou efeito por autonomia presumida; A6 não aprovado = B16 aprovado vale sozinho, sem
B16 pastas protegidas pendentes, nunca "nenhuma declarada"; A7 não aprovado = B16 aprovado fixa os
destinos, sem B16 cada destino de estado/método/roteiro/outbox/script/config/superfícies/evidências
fica pendente por fonte e mecanismo que precisa dele (a/c/e/g/h) fica pendente por destino, sem
criar a pasta padrão; A8 não aprovado = nenhuma rotina A8 criada nem atualizada, horários/canal
pendentes (automação B17 com cadência própria pode agendar se houver fuso governante e plataforma);
A9 não aprovado = estilo pendente (arquivo de estilo B15 aprovado vale sozinho; sem ele, a regra de
texto em nome da pessoa fica só com o não inventar contexto, sem a frase padrão); A10 não aprovado =
B10 aprovado vale sozinho, sem B10 jeito de aprender/decidir pendente e as frases do padrão A10 saem
do corpo dos arquivos; A11 não aprovado = nenhuma automação construída, mesmo com B17 respondido ou
prompt colado (fica registrada como pendente), rotinas A8 independentes não mudam. Agendamento
existente × mecanismo rejeitado, caído, A8/A11 não aprovado, sem fuso governante ou plataforma sem
agendamento: agendamento de nome musimax-* desse mecanismo nunca é atualizado nem mantido ativo como
vigente — a definição é registrada no inventário/backup e ele é desativado; plataforma que não
desativa, ele NÃO é removido por regra automática (remover é excluir/cancelar, exceção A2: com A2
não aprovado, e mesmo com A2 aprovado sem decisão expressa no caso, remoção só com decisão expressa
minha no caso concreto, registrada; sem essa decisão, pendência exata nomeada declarando o
agendamento não desativável aguardando decisão); sem poder desativar, pendência exata declarada,
rotina não declarada de pé e disparo que ocorrer só grava log/registro, sem efeito nem relatório. O
auditor confere na lista de agendamentos lida de volta: nenhum agendamento ativo de mecanismo
rejeitado/caído/não aprovado, e o destino dessa conferência é a tabela de mecanismos aprovados mais
a lista lida. Agendamento de mesmo nome cuja definição não é a do mecanismo (comando/destino não
reconhecível e sem registro anterior) não é sequestrado: colisão declarada e o aprovado nasce com
sufixo -2 registrado em todos os arquivos. Escrita e backup, toda escrita da instalação sem exceção
(4 arquivos, estado, metodo/, ficha, outbox, config, superficies.json, roteiro, Detail File,
CONFIG.md, evidência, log e backup): antes de escrever, conferir o destino sem abrir — symlink
(inclusive pendurado) só é escrito pelo alvo se o alvo estiver dentro do destino aprovado e fora de
pasta protegida, e o link é preservado; hardlink, grafia que só difere na caixa ou grafia NFC × NFD
do mesmo nome é o mesmo arquivo/destino por fail-closed — normalização Unicode na contenção, no
mesmo destino, no log, no item monitorado e no destino corrigido, porque mount insensível a
normalização funde NFC e NFD — em qualquer sistema ou pasta (macOS, Windows e Linux, inclusive mount
que não distingue caixa, pasta vazia, pasta só de dígitos/símbolos e raiz, destino ainda inexistente
incluído), salvo prova de que a pasta distingue caixa — entrada existente com letras dentro da pasta
cuja grafia de caixa trocada não é o mesmo arquivo, ou os dois arquivos existindo como inodes
distintos —, caso em que são arquivos distintos; falso positivo vira pendência declarada, nunca
escrita sobre protegido, e o outro nome é conferido contra governante/protegido antes, preservando o
inode ou declarando pendência; FIFO, dispositivo, socket ou diretório no lugar de arquivo é
pendência nomeada, nunca aberto, apagado nem substituído; pasta de destino symlinkada para fora do
aprovado ou para pasta protegida é pendência, sem escrita pelo apelido; arquivo existente acima de
100.000.000 de bytes não é copiado para backup nem sobrescrito — inventário registra nome, tamanho e
data, e a pendência é declarada. Backup não segue symlink para fora do aprovado: copia o link como
link, ou o alvo só se dentro do aprovado, declarando no inventário qual foi. Propagação frase a
frase de A10, tom (A3/B2), papel (A4/B2) e estilo (A9/B15) corrigidos, rejeitados ou não aprovados:
preencher placeholder não basta — cada frase do corpo que afirma o padrão (AGENTS regras 2, 3, 9 e
11; IDENTITY Quem sou, Personalidade, Relação, Papel no desenvolvimento, Como penso e me comunico,
Identidade profissional e Essência; SOUL seção 6; MEMORY Quem é e como aprende; metodo/, guia e
como-funciona-junto instalados) é substituída pela frase aprovada ou removida, e o auditor busca os
termos do padrão não vigente fora da tabela de aprovados. Vazamento de rejeitado, caído ou não
aprovado, mecanismo e exceção, todo arquivo: a remoção inclui título de seção/regra, numeração
(regras e seções renumeradas e toda remissão "regra N"/"seção N"/item atualizada), destino,
agendamento, superficies.json, roteiro, comando, placeholder, exemplo e menção como vigente em
FAQ/relatório — sobra só a linha na tabela de aprovados e a consequência no relatório; em especial
SOUL seção 14 itens 4, 5, 10 e 11 por mecanismo, AGENTS regras 1, 3, 5, 7, 12, 13, 14, 15 e 16, e
sem o mecanismo (a) nenhum destino sem estado (índice, ficha, outbox, roteiro, superficies.json,
Detail File) é citado como existente, vale o registro reduzido nomeado. Exceção rejeitada sai de
todas as listas, a lista final renumera e o texto rejeitado só fica na tabela. Escape de Markdown em
toda tabela instalada (índice valores/mecanismos/exceções/destinos, outbox, roteiro, ficha, Detail
Files): célula escapa, nesta ordem: barra invertida como `\\`, barra vertical como `\|`, crase como
`` \` ``, colchetes como `\[` e `\]`, parênteses sempre como `\(` e `\)` (sem julgamento de se
formariam link), exclamação sempre como `\!` e ênfase literal como `\*`, `\_` e `\~` (formas em code
span: o que se lê é exatamente o que se escreve) (dado literal em célula nunca vira link, imagem nem
ênfase), quebra de linha como `<br>` e `<`, `>` e `&` como entidade (`&lt;`, `&gt;`, `&amp;`) quando
não é HTML pretendido, com a contagem de colunas conferida na leitura de volta; dado dentro de code
span usa cerca de crases maior que a maior sequência de crases do conteúdo, barra vertical escapada
mesmo dentro do span e nenhum escape de barra invertida dentro do span (dentro é literal); comando
exato ou caminho com crase ou quebra de linha nunca vai em code span de uma crase — vai em bloco
cercado com cerca maior que a maior sequência de crases do conteúdo, ou como lista de argumentos
JSON; Limites fechados da coleta: superficies com até 10.000 itens (arquivos+urls; acima, FALHA sem
coletar nenhum — e o limite vale antes de enumerar os protegidos do log, sem lista enorme nem
comparação item a item), duplicado resolvido conferido em tempo linear por identidade/caminho em
tabela hash com caixa só nos representantes de mesmo casefold, prazo total de 900 segundos desde o
disparo cobrindo resolução de destinos, enumeração dos protegidos, trava, leitura de base/pendente,
duplicado, assinatura de arquivo e DNS/open/leitura de URL, cada URL em no máximo 60 segundos desde
o seu início e o total restante em cada abertura e em cada salto de redirecionamento (timeout da
operação é o menor dos dois, recalculado por salto; servidor lento no redirecionamento é FALHA de
prazo, nunca espera nova por salto), trava nascida como pasta temporária única renomeada sem
substituir, dono criado, renovado e removido só por `dir_fd` fixado na aquisição (identidade
divergente na aquisição ou depois falha sem efeito na trava vítima), remoção do pendente em todo
modo (coleta, confirmação e restabelecimento) reconfere a posse antes de remover, janela de queda do
processo no exchange nomeada (morto depois do exchange e antes de apagar o temporário, sobra
`.coleta-*.tmp` com o conteúdo antigo ao lado do alvo novo, sem limpeza automática prometida) e item
restante como FALHA declarada de prazo — coleta enorme sempre termina; idade da trava pelo mtime
mais recente entre diretório e dono.txt (heartbeat fresco de coleta de até 900 s nunca parece
obsoleto só pelo mtime do diretório). Contenção do log e da gravação de base/pendente pela
identidade do pai fixado por fd (dir_fd), não pelo caminho — pai symlink para a trava/pasta
protegida, pai renomeado para dentro da trava depois da fixação e alvo ainda inexistente dentro dela
são FALHA sem criar nada; todo open de pasta é O_NONBLOCK + fstat de diretório (pai FIFO nunca
pendura); temporário e rename dentro do pai fixado, nenhum passo reabre por caminho; pasta pai
inexistente só nasce componente a componente por dir_fd depois de fixar/conferir cada ancestral
contra os proibidos (nunca dentro da trava/proibido, na gravação, no log e na trava), temporário
conferido pelo fd com chmod/chown/xattr pelo fd e troca por link/exchange atômico onde o sistema
oferece, hardlink com contenção reconferida antes de truncar, log criado nunca apagado em erro,
posse da trava reconferida antes de cada escrita de pendente/base, janela residual declarada sem
troca atômica, contenção não-Linux sem /proc fail-closed e pasta pai enorme por scandir limitado,
linha escrita até completar com fsync de arquivo e pasta (escrita curta continua; write 0 é FALHA
declarada; escrita parcial do sistema pode intercalar com linha de outro processo — fsync é
durabilidade, não atomicidade da linha; remoção do pendente que falha nunca é engolida atrás de
SEM_NOVIDADE); título com quebra ou # vira uma linha só escapada; URL com espaço ou parêntese vai
sem link ou com destino escapado. Linha do outbox em EXECUTANDO sem trava tem reivindicado em,
heartbeat e prazo no formato fechado do template OUTBOX: sem heartbeat renovado e com prazo vencido,
a recuperação roda mesmo sem trava órfã. Gramática fechada da resposta única: formas aceitas são (1)
"aprovado", "ok", "sim" ou "pode" sozinhos = A+B+C inteiros; (2) lista explícita de itens/partes
("só A", "só B1–B8", "aprovado: A1, B1") = exatamente os listados; (3) correção/rejeição/exclusão
nomeada ("A1 sem (g)", "A2 sem (3)", "B8: ...", "aprovado só A, menos A8" = A1–A7 e A9–A11, B e C
não aprovados) — exclusão/rejeição expressa vence inclusão e aprovação genérica no ponto nomeado,
lista vence "aprovado" genérico, e silêncio só vale dentro de item aprovado. "não" sozinho, resposta
vazia, pergunta ("aprovado?") ou texto ambíguo sem item nomeado = NENHUM item aprovado: nada é
instalado nem escrito — nem musimax-dados-aprovados.md, nem tabela, nem backup — e o único retorno é
uma mensagem no chat declarando "nenhum item aprovado, nada instalado" com as formas aceitas acima;
responder de novo é comando extra da pessoa, fora da promessa de 2 comandos, nunca exigido de quem
responde numa forma aceita. A1 não aprovado, mapa corpo a corpo: nenhum mecanismo (a)–(i) entra em
arquivo nenhum — SOUL fica só com estrutura, autonomia/exceções/frase dos A aprovados e sem
princípios de mecanismo; IDENTITY derivado só de A4/B2/A3/B7/B8 aprovados; MEMORY só com dados B
aprovados, sem seção de automação/rotina de mecanismo (única exceção: a linha única do registro
reduzido quando A11+B17 aprovados, pela tabela fechada do destino da automação); AGENTS sem regras
de mecanismo (sem ficha/índice, portão, coleta, erro-vira-regra, registro, auditor, outbox, mensal e
princípios), só exceções/pastas/autonomia/estilo aprovados; nenhum destino de estado, metodo/,
outbox, roteiro, superficies.json, script, config, base, log ou agendamento de mecanismo é criado;
as tabelas registram "A1 não aprovado — nenhum mecanismo instalado" e o auditor confere ausência,
não cobra destino de mecanismo (automação A11+B17, se houver, confere só o registro do ramo da
tabela fechada (reduzido CONFIG+MEMORY sem A1/(a)/destino; (iii) completo menos superficies com
(a)+destino sem (c))). Fechos do mapa parcial: A3 não aprovado com A5 aprovado — a frase de parada
do A5 governa e NÃO fica pendente (pendente só sem A5); A7 não aprovado com B16 aprovado em branco —
branco NÃO remete ao padrão A7 não aprovado: cada destino fica pendente nomeado por fonte, sem criar
pasta padrão (o mesmo vale para B16 em branco sem A6: pastas protegidas pendentes, nunca "nenhuma
declarada"; e B18 em branco sem A2: adicionais pendentes, nunca "nenhuma adicional" — "nenhuma
adicional" só com A2 aprovado e B18 aprovado em branco e "nenhuma declarada" só com os dois
explícitos: A6 aprovado e B16 aprovado em branco (um só dos dois, ou qualquer um não aprovado: seção
pendente nomeada, nunca essa frase), hierarquia única em templates, guia e docs: o mapa deste bloco
vence qualquer instrução incondicional de template); A4 não aprovado, sem B2 aprovado e sem nome
existente — nome do agente fica seção pendente nomeada em IDENTITY/MEMORY/índice, título sem nome,
nenhum "Muse" presumido, e papel/traços/emoji também pendentes nomeados. (i) rejeitado com A9
aprovado: a base de estilo do A9/B15 mora na seção nomeada "Estilo de texto em nome da pessoa" do
AGENTS (fora das regras removidas com (i)) e numa linha da MEMORY — rejeitar (i) nunca apaga o A9
aprovado. Parte C inventaria só o conhecível antes da resposta (arquivos existentes lidos, conflitos
entre regra existente e padrões apresentados, destinos padrão candidatos); destino corrigido do B16
e conflito com adicional do B18 só são conhecíveis depois da resposta e têm ramo fechado sem
pergunta nova: conferidos contra pastas protegidas e contra todo outro destino, conflito segue a
precedência da parte C com regra suspensa citada, colisão destino×protegida ou destino×destino é
pendência nomeada sem escrever dentro, e o relatório declara o desfecho. Leitura prévia com a mesma
proteção da escrita (passo 1, governantes existentes, documento anexado, estado existente): nunca
abrir FIFO, dispositivo ou socket; diretório não é lido como arquivo; arquivo acima de 100.000.000
de bytes não é lido inteiro — inventário registra nome, tamanho e data e o plano declara "não lido
por tamanho"; symlink é resolvido e declarado antes de ler, alvo fora do aprovado ou em pasta
protegida não tem conteúdo lido nem citado, só o link entra no inventário; hardlink e grafia que só
difere na caixa são o mesmo arquivo por fail-closed em qualquer sistema ou pasta (macOS, Windows e
Linux, inclusive mount que não distingue caixa, pasta vazia, pasta só de dígitos/símbolos e raiz,
destino ainda inexistente incluído), salvo prova de que a pasta distingue caixa — entrada existente
com letras dentro da pasta cuja grafia de caixa trocada não é o mesmo arquivo, ou os dois arquivos
existindo como inodes distintos —, caso em que são arquivos distintos; falso positivo vira pendência
declarada, nunca escrita sobre protegido, declarado; credencial/token no conteúdo é redigido ANTES
de qualquer citação em plano, tabela, backup ou relatório — cita-se só "credencial presente em
`<arquivo>`, redigida", nunca o valor. Agendamento homônimo: só agendamento provadamente do
mecanismo (nome musimax-* E definição — comando/destino — conferindo com o mecanismo ou registro
anterior dele) entra no destino de desativar/remover quando o mecanismo é rejeitado/caído/não
aprovado; homônimo cuja definição não é a do mecanismo NUNCA é desativado, removido, rejeitado nem
aprovado — é colisão declarada e o aprovado nasce com sufixo -2 registrado, o homônimo intacto. Dado
da pessoa contendo chaves duplas não colide com placeholder: dado citado com ‹...› entre chaves
duplas é gravado escapado, cada par de chaves de abertura trocado por ‹‹ e cada par de fechamento
por ›› — menção explicativa a chaves duplas usa só a notação ‹...›, nunca o literal: zero literal de
chaves duplas fora de placeholder real nos templates e zero total nos docs copiáveis/instalados e
nos READMEs, com a nota "(dado citado, chaves escapadas)"; a varredura de zero placeholder e o
auditor procuram só nome em maiúsculas/underscore entre chaves duplas NÃO escapado, nunca cobram o
escapado como placeholder e nunca regravam o dado sem escape. Config de coleta declarada incompleta
é FALHA código 2 mesmo que parâmetros completassem os destinos — regra única no prompt (A7), no
script, no método seção 3 e no guia: parâmetro só vence o valor de chave presente em config
completa. Todo destino de escrita é conferido contra todo outro destino, inclusive o próprio script,
config, superficies, base, pendente, trava, dono, log e evidências, por caminho, symlink, hardlink e
caixa; e enumeração de protegidos que falhar é fail-closed: sem enumerar por completo o que não pode
ser sobrescrito (superficies ilegível/inválido/FIFO/enorme/"arquivos" não-lista), nenhuma escrita
protegida acontece nessa rodada — no log do script, nenhuma linha é escrita e a FALHA
reason=log_protected_unenumerable na saída é a evidência. Ordem do backup, inequívoca e sem exceção
de destino: inventário e backup datado conferido por leitura de volta contra o INVENTARIO.md vêm
ANTES de qualquer escrita da instalação — antes das tabelas aprovadas, do índice, da ficha de
instalação, da MEMORY, dos 4 governantes, de metodo/, do registro reduzido e de qualquer outro
destino, existente ou novo (destino existente só é tocado depois de copiado e conferido; a única
escrita anterior ao backup conferido é o próprio backup e o seu INVENTARIO.md); só depois do backup
conferido registram-se as tabelas aprovadas e escreve-se o resto, na ordem dos passos. Gramática
fechada de placeholder: nome é [A-Z][A-Z0-9_]* entre chaves duplas; placeholder descritivo é nome
seguido de QUALQUER separador que não seja letra maiúscula, dígito nem underscore — dois-pontos,
travessão, hífen, ponto e vírgula, vírgula, barra, parêntese, espaço ou quebra de linha — e
descrição até o fechamento, sem chaves duplas dentro da descrição; placeholder aninhado dentro de
outro é proibido (cada placeholder fecha antes do próximo abrir, substituição determinística bloco a
bloco); a lista fechada do guia e os templates têm exatamente os mesmos nomes, nos dois sentidos,
extraídos por todas as gramáticas (simples e descritiva com qualquer separador) — nome em template
fora da lista, ou na lista sem template e sem fonte/destino, é defeito. Destino corrigido no B16 com
caminho relativo, resolução fechada: relativo sem til resolve contra a pasta pessoal (home) da
pessoa, nunca contra a pasta de trabalho do executor nem contra o repositório; ~ sozinho e ~/
expandem para a home, ~outro-nome não expande e é pendência nomeada; normalização lexical primeiro
(segmentos . e .. resolvidos sem seguir symlink) e depois caminho real (realpath) para toda
comparação contra protegido e contra todo outro destino — symlink em qualquer trecho faz o destino
real ser o alvo, conferido antes de escrever, com o link preservado; o caminho final registrado em
tabelas, índice, ficha, comando e agendamento é sempre o absoluto resolvido, nunca o relativo como
escrito. Escape de Markdown fora de tabela e de comando, corpo e título de arquivo governante: dado
citado da pessoa nunca entra como HTML cru — <, > e & viram entidade (&lt;, &gt;, &amp;) em corpo,
título e célula, e HTML pretendido só existe onde o template aprovado o traz, nunca vindo do dado;
crase em dado citado no corpo vai em code span com cerca maior que a maior sequência de crases do
conteúdo ou escapada como \`, nunca solta abrindo code span; título governante é uma linha só:
quebra de linha vira espaço, # inicial ou em sequência vira \#, < > & viram entidade e crase fica
literal escapada, sem code span nem link dentro do título. No script de coleta, ambiguidade de
invocação é fail-closed do log: parâmetro repetido qualquer (única exceção --proprio, que acumula),
flag repetida, chave JSON duplicada qualquer na config, argumento desconhecido ou valor ausente
tornam a enumeração de protegidos impossível — nenhuma linha de log é escrita em destino nenhum
nessa rodada, nem na primeira ocorrência, e a saída traz FALHA reason=log_protected_unenumerable
junto da falha original; --log sem valor nunca cai para o log da config. Enumeração única e
completa: cinco casos sem linha de log, os mesmos em todo lugar que os cita: (1) nenhum destino de
log dado nem extraível (sem --log e config ausente/ilegível sem log); (2) --log sem valor (nunca cai
para o log da config); (3) log em destino sem permissão de escrita ou não regular
(log_write_failed); (4) log em destino protegido (log_self_referential); (5) lista de protegidos não
enumerável por completo — superficies ilegível, destino de base/superficies/raiz não extraível (sem
--superficies/--base/--raiz-estado, item relativo sem raiz, ou config incompleta sem
base/superficies/raiz) ou ambiguidade de invocação (parâmetro/flag repetido, chave duplicada na
config, argumento desconhecido, valor ausente) — (log_protected_unenumerable); nos casos (4) e (5) o
protegido fica intacto e nenhuma linha é escrita em lugar nenhum; em todos os cinco, a saída FALHA
código 2 é a evidência, e o destino do log é validado contra os protegidos antes de qualquer efeito
(trava, pendente ou base). Versão do repositório não é fixada no prompt (links e ZIP apontam a
branch principal): vale o conteúdo lido na instalação, registrado no índice/ficha com data e, se
legível, commit/hash lido; se o repositório mudar entre copiar e colar e o bloco lido divergir do
prompt colado (itens diferentes), o agente para antes de qualquer escrita, declara a divergência,
não instala pela metade nem mistura versões — nada é escrito nesse ramo (nem backup, nem tabela, nem
registro) e o único retorno é uma mensagem no chat; retomar exige colar o prompt novo da versão lida
e responder de novo ao bloco, comando extra da pessoa fora da promessa de 2 comandos, nunca exigido
de quem colou e respondeu numa forma aceita da mesma versão. TABELA FECHADA DO DESTINO DA AUTOMAÇÃO
(a mesma no passo 4, no passo 6, nas bordas e no FAQ; ramo a ramo, nesta ordem de precedência): (i)
sem nenhum A aprovado, ou A11 não aprovado, ou B17 sem objetivo e sem prompt colado: nenhuma
automação construída e nenhum CONFIG criado — B17/prompt fica só registrado como pendente no destino
existente do ramo (registro único só-B, ou índice/ficha de instalação/MEMORY conforme os A
aprovados) e as rotinas A8 não mudam; (ii) A11 aprovado com objetivo no B17 ou prompt colado, mas A1
não aprovado, ou (a) rejeitado/caído, ou (a) aprovado sem destino fixado (A7 não aprovado e B16 não
aprovado ou em branco): registro reduzido único — `CONFIG.md` em `~/workspace/automacoes/<slug>/`
com a lista fechada de campos e uma linha na MEMORY (nome, cadência, canal, onde mora a CONFIG,
evidência ou bloqueio), sem ficha, índice, superficies.json, roteiro nem Detail File, sem criar a
pasta padrão de estado e sem seção de automação além dessa linha; (iii) A11+B17 com (a) aprovado e
destino fixado (A7 aprovado ou B16 respondido), sem (c): registro completo menos superficies — ficha
`frentes/<slug>/ESTADO.md` e `automacoes/<slug>/CONFIG.md` no local aprovado com a mesma lista
fechada de campos, roteiro só com (h), índice e MEMORY, sem superficies.json nem script; (iv) idem
com (c): registro completo com superficies.json na cobertura exata do passo 4.6. Em (ii)–(iv),
agendamento próprio `musimax-automacao-<slug>` só com cadência agendada, fuso governante quando a
cadência depende de fuso e plataforma com agendamento (cadência manual ou em branco, sem fuso ou sem
plataforma: nenhum agendamento fingido, instrução e pendência na CONFIG); outbox só com (g) aprovado
e destino de estado fixado — sem (g) ou no ramo reduzido nenhum outbox é prometido; bloqueio de
acesso ou dado registra-se no destino do próprio ramo (ficha no completo, CONFIG+MEMORY no
reduzido), sem agendamento nem superficies de URL. Slug alocado depois do reservado
`instalacao-musimax` e das frentes B8 aprovadas, colisão com sufixo -2, -3, ficha/CONFIG separados
por automação; pasta `automacoes/<slug>` ou `frentes/<slug>` pré-existente com conteúdo que não é
desta automação registrada é colisão explícita: ganha sufixo -2, -3 e nunca é mesclada, sobrescrita
nem reaproveitada (mescla só ficha/CONFIG existente da mesma automação já registrada). Credencial
por composição invertida em todo lugar que a cita: prefixo sensível seguido de qualquer separador
não-alfanumérico mascara tudo depois do primeiro separador, preservando só a extensão final
conhecida da lista sem valor (`password.txt` fica; extensão antes do segredo, segredo curto como
extensão final e extensão desconhecida mascaram), espaço em texto solto vale igual a chave
(`password <frase>`, `secret.txt <frase>`), nome sensível com mais de 80 caracteres mascara igual,
XML com dois-pontos em qualquer posição da tag/atributo mascara, tabela de homóglifos completa para
a família (Σ e demais gregos/cirílicos que imitam letra latina), sobremáscara de caminho/prosa
declarada (`password-policy.txt` vira `password-***.txt`, identidade pelo hash); `--proprio`
restabelece item de arquivo e de URL exatamente como está em `arquivos`/`urls`; limite
`dir_fd`/Windows declarado: `dir_fd` fixado é mecanismo POSIX (Linux/macOS), o Python no Windows não
suporta `dir_fd` e lá o script sai FALHA declarada sem prometer trava nem escrita atômica, promessa
igual ao mecanismo.


## Limites honestos do método

- **Método não é garantia de resultado.** Ele garante processo: especificação
  antes, estado externo durante, registro e auditoria antes do "pronto".
  Resultado continua dependendo do mundo e das suas decisões nas exceções.
- **Auditor separado custa tempo e contexto.** É proporcional ao risco — mas
  não é grátis. Item trivial com auditoria completa é desperdício declarado,
  não virtude.
- **Estado externo só funciona se for lido.** Ficha que ninguém abre antes de
  agir é arquivo morto. O portão é: tarefa com estado começa pela ficha da
  frente, mesmo parecendo pequena.
- **Script quebra quando a fonte muda — e não vê atrás de login.** Por isso
  falha de leitura é novidade (seção 3), a auditoria mensal audita os
  scripts e lê as superfícies só-login declaradas no roteiro, e coleta
  externa promete só o que baixa sem credencial.
- **Outbox não torna efeito externo reversível, nem é trava mágica.** A exclusividade vale sob a
  trava de diretório `outbox.lock/` no mesmo sistema de arquivos; sem essa atomicidade, executor
  único designado e promessa reduzida por escrito. Ele impede duplicar e sumir dentro desse desenho;
  desfazer o que já foi publicado continua sendo outra operação, às vezes
  impossível. Por isso o portão de especificação vem antes.

---

<sub>Parte do [MusiMax](https://github.com/GabrielBranquinho/musimax) — ambiente primeiro, automação
depois.</sub>
