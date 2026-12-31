# Instalação e primeira semana

IDIOMA E EXCEÇÕES TÉCNICAS (critério único, o mesmo no cabeçalho do prompt de instalação, nos arquivos do passo 1 e no auditor): a prosa instalada vai no idioma aprovado (A3/B4; corrigir o idioma traduz fielmente templates/docs, que estão em português); as exceções técnicas nomeadas ficam exatamente como escritas em qualquer idioma, nunca traduzidas nem apagadas, item a item: `SOUL.md`, `IDENTITY.md`, `MEMORY.md`, `AGENTS.md`, `ESTADO-FRENTE.md`, `OUTBOX.md`, `INDICE-ESTADO.md`, `metodo-operacional.md`, `agente-de-especificacao.md`, `como-funciona-junto.md`, `instalacao-e-primeira-semana.md`, `evidencias.md`, `musimax-estado/`, `INDICE.md`, `frentes/<slug>/ESTADO.md`, `metodo/`, `coerencia/ROTEIRO.md`, `auditorias/`, `evidencias/`, `outbox.md`, `superficies.json`, `scripts/coleta_estado.py`, `scripts/coleta-config.json`, `estado-coleta.json`, `estado-coleta.json.pendente.json`, `estado-coleta.json.lock/`, `coleta-disparos.log`, `INVENTARIO.md`, `automacoes/<slug>/CONFIG.md`, `outbox.lock/`, `outbox.lock.recuperacao-<data-hora>-<executor>/`, `musimax-metodo/`, `musimax-auditorias/`, `musimax-evidencias/`, `musimax-dados-aprovados.md`, `backup-antes-do-musimax-AAAA-MM-DD/`, `rotina-monitoramento.md`, `coerencia/rotina-auditoria-mensal.md`, `evidencias-teste/arquivo-teste-executor.md`, `dono.txt`, `frente-1/frente-2`, `instalacao-musimax`, `automacao-<posição>`, `"arquivos"`, `"urls"`, `musimax-monitoramento-diario`, `musimax-auditoria-coerencia-mensal`, `musimax-coleta-diaria`, `musimax-automacao-<slug>`, `musimax-vigia-<slug>`, `trabalho`, `formacao`, `objetivos`, `projetos`, `como-aprende`, `estudos`, `financas`, `familia-saude-valores`, `equipamentos`, `conteudo-publico`, `automacoes`, `superficies`, `base`, `raiz_estado`, `log`, `fuso`, `--superficies`, `--base`, `--raiz-estado`, `--log`, `--fuso`, `--config`, `--confirmar-base`, `--restabelecer`, `--proprio`, `SEM_NOVIDADE`, `NOVIDADE`, `FALHA`, `BASE_CONFIRMADA`, `BASE_RESTABELECIDA`, `reason=`, `item=`, `detail=`, `tz=`, `mode=`, `exit=`, `output=`, `file:`, `url:` e os valores de `reason=` do script, `PENDENTE`, `EXECUTANDO`, `CONFIRMADO`, `INCERTO`, `acao`, `alvo`, `conteudo_sha256`, `discriminador`, `frente`, `"não informado"` — mais os nomes de placeholder entre chaves duplas e a docstring bilíngue do script. Fora dessa lista, do dado citado da pessoa e de nome próprio/URL, português restante em instalação em outro idioma é defeito que o auditor aponta; os estados do outbox e o valor literal "não informado" da chave fuso são glossados uma vez, no idioma aprovado, onde aparecerem primeiro. Aprovação só A ou A+B parcial segue o mapa determinístico do passo 3 do prompt: item B aprovado em branco usa o destino de branco do próprio item; item B não aprovado nunca usa destino de branco nem valor presumido — a parte dependente fica como seção pendente nomeada ("Pendente de aprovação — `B<n>` (`<tema>`): nenhum dado, destino de branco ou valor presumido aplicado") nos arquivos governantes indicados no mapa, sem placeholder, sem "nenhuma adicional" (B18), sem "nenhuma declarada" (B16), sem nome inventado (B1/B2), sem seção apagada de B5–B15 não aprovado e sem ficha, Detail File, automação ou fuso de item não aprovado; o auditor usa a variante pendente desse mapa, com zero placeholder também nas seções pendentes. Idioma corrigido na resposta não gera pergunta extra nem frase exata sem aprovação: a frase de parada é a exata escrita pela pessoa, ou o equivalente literal aprovado pela regra do A3, ou a seção pendente nomeada quando não houver equivalente inequívoco; o idioma da resposta, sozinho, não corrige o A3. RAMO SEM PYTHON/SHELL (nomeado e condicionado): só existe se o mecanismo (c) estiver vigente — o que exige (a) vigente; (c) rejeitado, ou caído porque (a) foi rejeitado, o ramo não se aplica: nenhum script, config ou `superficies.json` é instalado por este ramo, nenhuma rotina diária de leitura é criada e nenhuma pendência de Python/shell é declarada. Com (c) vigente e sem interpretador `python3` ou sem shell/executor capaz de rodar o comando exato aprovado, script, config e `superficies.json` são instalados e o comando fica registrado, mas coleta, linha de base, teste de silêncio e teste de executor NÃO são executados nem prometidos; a pendência é nomeada só em destinos existentes nesse ramo (índice, ficha de instalação, MEMORY, AGENTS e relatório — sem (a) não há índice nem ficha, e sem (a) o (c) caiu, logo o ramo nem abre). Novidade sem base não se promete: sem linha de base executada, a rotina diária de despertar, com fuso e canal aprovados, lê as superfícies registradas e compara só contra o último registro manual de referência gravado na ficha de instalação e no índice (superfícies lidas, data/hora e fato observado); na primeira leitura, sem referência anterior, grava essa referência e reporta "referência manual inicial registrada — novidade anterior não aferível", sem alegar novidade nem silêncio; nas seguintes, só reporta diferença contra essa referência ou falha de leitura, atualizando a referência depois de reportar; sem destino gravável para a referência, reporta o estado lido a cada rodada declarando novidade não detectável — nunca silêncio como se fosse `SEM_NOVIDADE`. O auditor confere a pendência nomeada, a referência manual e a ausência de evidência falsa, sem reprovar pela execução ausente; quando houver Python/shell, a linha de base final e o teste de silêncio rodam antes de qualquer alegação de silêncio. Sem A aprovado ("só B", "só B1–B8" ou B/C sem A), este arquivo não é instalado nem copiado: o único arquivo escrevível desse ramo é ~/workspace/musimax-dados-aprovados.md, e nenhum template, mecanismo, exceção, tabela ou fusão entra.  Quoting do comando literal aprovado, regra única: cada valor substituído é UM argumento; em shell POSIX vai entre aspas simples, com cada aspas simples interna trocada por '\'' — espaço, aspas duplas, $, ;, &, |, <, >, crase e quebra de linha dentro das aspas simples são literais, sem expansão nem comando novo, e o mesmo vale para --proprio '<item>' (item com quebra de linha inclusive) e --fuso 'não informado'; executor sem shell POSIX recebe a lista de argumentos (argv) ou o --config, nunca o texto colado sem aspas. Parâmetro repetido é FALHA reason=repeated_parameter (única exceção --proprio, que acumula; item repetido conta uma vez), chave JSON duplicada é FALHA reason=duplicate_json_key, e valor na forma --parâmetro=<valor> também é um argumento só. Saída e log do script são tokens neutros em qualquer idioma (SEM_NOVIDADE/BASE_CONFIRMADA/BASE_RESTABELECIDA; NOVIDADE/FALHA reason=<código> item=/detail= em texto JSON de uma linha só; log tz=/mode=/exit=/output=), sem português fora da lista de exceções. --confirmar-base sem arquivo pendente: sem novidade, SEM_NOVIDADE código 0 e nada confirmado; com novidade, FALHA reason=confirm_no_pending código 2.

> **Rótulo:** este é o guia da instalação **manual (alternativa)** e da
> primeira semana. O caminho principal é o prompt único do
> [README](https://github.com/GabrielBranquinho/musimax) — colar, responder uma vez, pronto. Use este
> guia se preferir copiar arquivo por arquivo, ou para os testes da
> primeira semana depois de instalar por qualquer caminho.

> **Em uma frase:** você copia quatro arquivos-modelo para a sua conta do Muse,
> preenche os espaços marcados, aprova um bloco único de padrões — e na primeira
> semana testa, de propósito, as três coisas que fazem o sistema valer a pena:
> discordância fundamentada, delegação com ficha e correção que vira regra.

Tempo de instalação **estimado** (estimativa do autor, sem medição pública
em instalações de terceiros; varia com seus arquivos e respostas): 30 a
60 minutos no total, cerca de 15 de atenção sua na resposta ao bloco
único; o resto é leitura, escrita e conferência do agente. Não precisa saber programar. No caminho principal
são exatamente 2 comandos seus: colar o prompt do README e responder uma
vez ao bloco único. Se travar em algum passo, o erro mais
comum de cada etapa está listado na seção 6.

Caminho, horário e nome de agendamento citados neste guia são os padrões aprovados do bloco (A7/A8): valor corrigido na calibração substitui todas as ocorrências na cópia instalada em `metodo/`.

Antes de começar, vale ler [como-funciona-junto.md](como-funciona-junto.md)
para saber o que cada arquivo faz. Este guia é o passo a passo; aquele é o
porquê.

---

## 1. Pré-requisito

- **Uma conta Muse ativa**, com acesso aos arquivos do agente (`SOUL.md`,
  `IDENTITY.md`, `MEMORY.md`, `AGENTS.md`) e ao espaço de trabalho
  (`~/workspace/`). É nesses arquivos que o MusiMax mora: ele não é um
  programa separado, é o conteúdo e as regras dentro deles.
- **Python 3 e shell para o script de coleta** (mecanismo (c)): sem interpretador `python3` ou sem shell/executor capaz de rodar o comando exato aprovado, vale o ramo sem Python/shell nomeado abaixo — instalação continua, silêncio do script não é prometido.
- **Os templates deste repositório** (pasta `templates/`), baixados ou abertos
  para copiar.
- **Atenção para responder ao bloco único** (estimativa: cerca de 15 minutos). Não instale com pressa entre
  duas reuniões: a qualidade da MEMORY inicial decide quanto o agente vai
  acertar na primeira semana.

> **Segurança, antes de tudo:** nenhum template pede senha, token, chave ou
> dado bancário — e você nunca deve escrever credencial em arquivo de memória
> ou convenção. Se algum modelo que você encontrar por aí pedir isso, não é
> deste sistema. Senha mora no cofre de credenciais da plataforma, nunca em
> texto.

## 2. Calibração: bloco único numerado, 2 comandos no total

**Ambiente primeiro, automação depois.** A sequência canônica é a mesma
no prompt, neste guia e no método: ler repositório e arquivos atuais da
pessoa → bloco único (mecanismos A1 e exceções A2 corrigíveis/rejeitáveis
na mesma resposta) → tabelas de aprovados → backup datado com inventário
conferido → 4 arquivos mesclados com a precedência da fusão → mecanismos
aprovados criados nos destinos nomeados (índice, método com os 4
documentos preenchidos, fichas, Detail Files com dado, outbox,
superfícies, roteiro de coerência, script testado com base provisória confirmada e coleta SEM_NOVIDADE,
auditorias) → as rotinas aprovadas agendadas e conferidas na lista, no
canal aprovado → automação pedida/colada construída, testada e registrada
por completo → **linha de base final e teste de silêncio, depois da
última escrita monitorada** → auditor separado confere a instalação (sem o mecanismo (f): sem auditor, com o mapa de remoção do A1 aplicado e a evidência em `evidencias/`) →
relatório final sem pergunta nova, no canal aprovado. O prompt completo, com os itens
A1–A11, B1–B18 e o plano de fusão (parte C), está no
[README](https://github.com/GabrielBranquinho/musimax) — ele é a fonte única do texto de instalação; este
guia não repete uma segunda versão para não divergir.

O que esperar — e o que cobrar:

- **Exatamente 2 comandos seus:** colar o prompt (com automação/documento
  juntos, se quiser) e responder uma vez ao bloco único. Pergunta fora do
  bloco, confirmação do que já está no bloco ou segundo onboarding para a
  automação é defeito — corrija na hora; essa já é a primeira correção
  virando regra (seção 5, teste 3).
- **Leitura antes da fusão.** O plano de fusão (parte C) só aparece depois
  de o agente ler seus arquivos atuais, dizendo o que existe e o que será
  preservado. Backup datado em
  `~/workspace/backup-antes-do-musimax-AAAA-MM-DD/` com inventário
  (existente com tamanho ou "inexistente na instalação"), precedência
  explícita (exceção aprovada e pasta protegida governam sobre regra
  existente contrária, suspensa e citada; correção do bloco vence
  template e regra existente; fato/regra seu vence o template no resto),
  nada seu apagado em silêncio — tudo aprovado no mesmo
  "aprovado", sem comando extra.
- **Ele escreve só o que tem fonte.** Resposta sua, arquivo anterior,
  documento anexado ou padrão do bloco. Fato "completado" sem fonte na
  MEMORY contamina tudo depois; campo sem fonte, em item aprovado, é "não informado" ou
  seção apagada; em item B não aprovado, é seção pendente nomeada pelo mapa determinístico, nunca destino de branco.
- **Mecanismo prometido = destino criado e conferido.** Índice, método com
  os 4 documentos em `~/workspace/musimax-estado/metodo/` (placeholders
  preenchidos, links íntegros), regra 16 do
  portão no AGENTS com o SOUL mandando consultá-la, ficha por frente,
  outbox, `superficies.json` no formato declarado, roteiro de coerência
  derivado das superfícies registradas, os agendamentos aprovados
  listados contra os valores aprovados com canal conferido (ou pendência
  declarada), automação com registro completo e evidência ou bloqueio
  exato e, depois da última escrita monitorada, linha de base final +
  teste de silêncio registrados na pasta de evidências (`auditorias/` com (f); sem (f), `evidencias/`). Sem essa
  evidência, o relatório declara a pendência — não afirma que está de pé.
- **Auditor separado da instalação** (se o mecanismo (f) foi aprovado;
  rejeitado, o relatório declara "auditoria rejeitada na calibração" e a
  evidência de coleta/teste fica em `evidencias/`). Quem instalou não se
  audita: um agente separado confere, contra as tabelas de aprovados e
  com checklist derivado delas (só cobra mecanismo aprovado; sem (a),
  audita o registro reduzido como reduzido), zero placeholder e links íntegros em todos os
  arquivos instalados, mecanismo rejeitado ausente como regra vigente,
  lista final de exceções, adicionais e pastas protegidas idênticas em
  todos os arquivos governantes sem remissão, nenhum exemplo fictício em
  arquivo governante e os de `metodo/` rotulados, precedência aplicada,
  regra 16 do portão se aprovada, backup contra o inventário,
  preservação, destinos (incluindo roteiro de coerência), fusão com inventário/backup/fusão também do estado existente (local atual e aprovado, índice, fichas, outbox e trava, superficies.json, roteiro, metodo/, scripts e base, auditorias/evidencias com o log, CONFIGs, Detail Files e agendamentos de mesmo nome com definição registrada), preservando/mesclando o estado sem duplicar agendamento — agendamento existente de mesmo nome segue UMA VERDADE SÓ, campo a campo (horário, fuso, canal, comando/destinos): correção expressa no bloco para aquele campo (inclusive destino corrigido no B16, para o comando) vence e o agendamento existente de mesmo nome é atualizado no lugar, depois do backup, só nesse campo, para o valor expresso; silêncio naquele campo contra definição existente diferente do padrão preserva o campo existente como valor governante, registra "padrão não aplicado por agendamento existente contrário" na tabela e propaga o existente para arquivos e comando; sem agendamento existente, vale o padrão aprovado. Nunca atualizar campo em silêncio nem preservar campo corrigido expressamente; comando antigo só sobra vigente no campo preservado por silêncio, e aí ele é o governante declarado, não resíduo, e nunca há duplicação; sem poder atualizar campo corrigido expressamente, desativa/remove o antigo e cria o aprovado conferindo a lista, e sem poder nenhum dos dois a rotina não é declarada de pé nesse campo e a pendência exata é declarada, subcampo parcial com destino fechado (B7 prazo sem objetivo registrado sem inventar objetivo; B15 sem conta mantém a seção e as regras respondidas, sem superficies/roteiro; pendência B8/B9 sub-subcampo a sub-subcampo sem descrição/dono/data inventados; primeira linha da MEMORY sem vírgula resíduo; IDENTITY existente × B2 em branco preserva traço/emoji no silêncio e substitui na resposta), outbox com executor/versão/trava, script, agendamentos com canal e modo
  conferidos, automação com registro completo e teste de silêncio depois
  dela. Sem auditor
  disponível, o relatório diz "instalação não auditada e pendente de
  auditoria".
- **Exceções e pastas protegidas em voz alta no relatório:** a lista final aprovada (padrão: (1) gastar qualquer valor; (2) comercial, proposta ou sensível; (3) excluir ou cancelar; (4) falar por você fora do texto aprovado; (5) tornar público o que é privado; (6) reescrever histórico), mais as adicionais respondidas ou "nenhuma adicional", e as pastas protegidas ou "nenhuma declarada" — mesmo texto em todos os arquivos governantes, sem remissão. Se divergir entre arquivos, é defeito a corrigir no mesmo ciclo.

Aprovação só A ou A+B parcial segue o mapa determinístico do passo 3 do prompt: item B aprovado em branco usa o destino de branco do próprio item; item B não aprovado nunca usa destino de branco nem valor presumido — a parte dependente fica como seção pendente nomeada ("Pendente de aprovação — `B<n>` (`<tema>`): nenhum dado, destino de branco ou valor presumido aplicado") nos arquivos governantes indicados no mapa, sem placeholder, sem "nenhuma adicional" (B18), sem "nenhuma declarada" (B16), sem nome inventado (B1/B2), sem seção apagada de B5–B15 não aprovado e sem ficha, Detail File, automação ou fuso de item não aprovado; o auditor usa a variante pendente desse mapa, com zero placeholder também nas seções pendentes. Idioma corrigido na resposta não gera pergunta extra nem frase exata sem aprovação: a frase de parada é a exata escrita pela pessoa, ou o equivalente literal aprovado pela regra do A3, ou a seção pendente nomeada quando não houver equivalente inequívoco; o idioma da resposta, sozinho, não corrige o A3. RAMO SEM PYTHON/SHELL (nomeado e condicionado): só existe se o mecanismo (c) estiver vigente — o que exige (a) vigente; (c) rejeitado, ou caído porque (a) foi rejeitado, o ramo não se aplica: nenhum script, config ou `superficies.json` é instalado por este ramo, nenhuma rotina diária de leitura é criada e nenhuma pendência de Python/shell é declarada. Com (c) vigente e sem interpretador `python3` ou sem shell/executor capaz de rodar o comando exato aprovado, script, config e `superficies.json` são instalados e o comando fica registrado, mas coleta, linha de base, teste de silêncio e teste de executor NÃO são executados nem prometidos; a pendência é nomeada só em destinos existentes nesse ramo (índice, ficha de instalação, MEMORY, AGENTS e relatório — sem (a) não há índice nem ficha, e sem (a) o (c) caiu, logo o ramo nem abre). Novidade sem base não se promete: sem linha de base executada, a rotina diária de despertar, com fuso e canal aprovados, lê as superfícies registradas e compara só contra o último registro manual de referência gravado na ficha de instalação e no índice (superfícies lidas, data/hora e fato observado); na primeira leitura, sem referência anterior, grava essa referência e reporta "referência manual inicial registrada — novidade anterior não aferível", sem alegar novidade nem silêncio; nas seguintes, só reporta diferença contra essa referência ou falha de leitura, atualizando a referência depois de reportar; sem destino gravável para a referência, reporta o estado lido a cada rodada declarando novidade não detectável — nunca silêncio como se fosse `SEM_NOVIDADE`. O auditor confere a pendência nomeada, a referência manual e a ausência de evidência falsa, sem reprovar pela execução ausente; quando houver Python/shell, a linha de base final e o teste de silêncio rodam antes de qualquer alegação de silêncio.

Aprovação só de B ("só B", "só B1–B8" ou B/C sem A) não instala nada deste guia: nenhum template, mecanismo, exceção, tabela, rotina, automação ou fusão; o único arquivo escrevível é ~/workspace/musimax-dados-aprovados.md com os dados B aprovados em prosa e os não aprovados como pendência (dentro de pasta protegida do B16 aprovado ou sem escrita possível, nenhum arquivo e bloqueio declarado no chat), e o relatório sai no chat da instalação. Idioma corrigido no bloco traduz a prosa instalada; as exceções técnicas da lista única do cabeçalho deste guia ficam exatamente como escritas, item a item, e o auditor confere por essa mesma lista. Guarde o bloco respondido ou um resumo dele na ficha
`frentes/instalacao-musimax/ESTADO.md`: é a evidência do que foi combinado.

## 3. Copiar cada template para onde (depois do bloco aprovado)

Cada template tem uma casa. Copiar para o lugar errado é o erro nº 1 de
instalação (seção 6), porque o agente lê cada arquivo com uma expectativa
diferente:

| Template | Vai para | O que o agente espera encontrar lá |
|---|---|---|
| `templates/SOUL.md` | `~/SOUL.md` | Princípios de como pensar e agir. |
| `templates/IDENTITY.md` | `~/IDENTITY.md` | Quem o agente é: nome, tom, papel. |
| `templates/MEMORY.md` | `~/MEMORY.md` | Fatos sobre você, decisões e estado dos projetos. |
| `templates/AGENTS.md` | `~/AGENTS.md` | Convenções de trabalho e lições registradas. |

Passo a passo:

1. **Faça backup do que já existe.** Copie os arquivos atuais que existirem
   para `~/workspace/backup-antes-do-musimax-AAAA-MM-DD/` (data do dia da
   instalação) e grave um `INVENTARIO.md` na pasta listando os 4
   (SOUL/IDENTITY/MEMORY/AGENTS) como existente (com tamanho) ou
   "inexistente na instalação" — arquivo que não existe não é copiado nem
   inventado, e a ausência fica registrada. Instalação boa é reversível: se
   não gostar, você volta atrás em um minuto.
2. **Copie um template de cada vez** para o destino da tabela. Se já houver
   conteúdo seu no destino, preserve e mescle em vez de substituir
   apagando (backup do passo 1 antes; nada seu sai sem a sua aprovação). Não misture: não cole o SOUL dentro da MEMORY "para ficar tudo
   junto" — a separação é o mecanismo (veja
   [como-funciona-junto.md](como-funciona-junto.md), seção 1).
3. **Confira lendo de volta.** Abra cada arquivo no destino e confirme que o
   título e as seções são os do template certo. Trinta segundos aqui evitam a
   semana inteira de "o agente está estranho" por arquivo trocado.
4. **Crie os destinos dos mecanismos** (sem eles, você instalou só os
   princípios): `~/workspace/musimax-estado/INDICE.md` a partir de
   `templates/INDICE-ESTADO.md`; método completo, Agente de Especificação, como-funciona-junto e este
   guia copiados para `~/workspace/musimax-estado/metodo/` (ou local
   aprovado), placeholders preenchidos e links ajustados
   (e a regra resumida completa do portão escrita no seu `AGENTS.md`, regra
   16, com o `SOUL.md` mandando consultá-la); uma ficha por frente em
   `~/workspace/musimax-estado/frentes/<slug>/ESTADO.md` a partir de
   `templates/ESTADO-FRENTE.md` (mais `frentes/instalacao-musimax/`);
   Detail Files pela tabela fechada de Detail Files de slug fixo (trabalho B5, formacao B6, objetivos B7 objetivo ou prazo, projetos B8, como-aprende B10 respondido, estudos B11, financas B12, familia-saude-valores B13, equipamentos B14, conteudo-publico B15 qualquer subcampo mesmo sem conta, automacoes B17; ponteiro na seção da MEMORY e linha na lista final só onde o arquivo nasce; B1/B2/B3/B4/B9/B16/B18 não criam arquivo, por regra fechada); slug instalacao-musimax reservado antes das frentes; ordem fechada reservado → frentes B8 → automação B17 no mesmo espaço `frentes/<slug>`, colisão automação×frente ou com o reservado ganha sufixo -2, -3 com ficha separada; outbox em `~/workspace/musimax-estado/outbox.md` com trava órfã reivindicada por renomeação atômica para `outbox.lock.recuperacao-<data-hora>-<executor>/`, dono lido, superfície real conferida, transição gravada (INCERTO se não der para saber, CONFIRMADO/PENDENTE pela evidência) com executor de recuperação e versão anterior +1, leitura de volta e só então remoção da trava renomeada; `superficies.json` no formato
   `{"arquivos": ["frentes/<slug>/ESTADO.md", ...], "urls": ["https://...",
   ...]}` — cobertura exata do passo 4f em `arquivos` (governantes, índice, fichas, outbox, roteiro, metodo/, Detail Files, CONFIGs, script, config, superficies.json, arquivo local de superfície registrada) (auditorias/, evidencias/, base, pendente, trava e log nunca entram, exceto o arquivo de teste do executor durante o teste) e só URL pública sem credencial e
   com host público em `urls`, que o script baixa sem credencial (URL com
   credencial embutida ou host privado/local ele rejeita como FALHA);
   superfície só com login fica só no roteiro; roteiro de coerência em
   `~/workspace/musimax-estado/coerencia/ROTEIRO.md`, derivado das
   superfícies registradas; script em
   `~/workspace/musimax-estado/scripts/coleta_estado.py` (primeira execução fecha o procedimento: coleta sai "NOVIDADE reason=new_item"/código 2 e grava só o pendente — esperado, não falha, ainda não
   é base; depois `--confirmar-base` grava a base provisória
   (BASE_CONFIRMADA/código 0) e nova coleta chega literalmente a
   SEM_NOVIDADE/código 0; a base final vem depois, no passo 7); pasta
   de evidências (`auditorias/` com (f); sem (f), `evidencias/`). Exemplo fictício nos docs copiados para `metodo/` fica
   rotulado como fictício; em arquivo governante (SOUL/IDENTITY/MEMORY/
   AGENTS/índice/ficha/outbox) apaga-se sempre. Mecanismo rejeitado no
   bloco não ganha destino; exceção rejeitada sai da lista em todos os
   arquivos governantes, com a contagem da lista final.
5. **Agende as duas rotinas e confira na lista:** (só as dos mecanismos aprovados: diária só com (c), mensal só com (h); sem (c), nenhum script/superficies/monitoramento; sem (h), nenhum roteiro/mensal) monitoramento diário no
   horário aprovado (padrão 21h) no seu fuso, nome
   `musimax-monitoramento-diario`, rodando o script primeiro (arquivo local
   + URL pública, sem credencial; decisão pelo código de saída: 0 =
   silêncio para você, 2 = uma mensagem curta com o fato e o resumo do dia
   junto; com o executor agendado `musimax-coleta-diaria` cumprindo os 4 critérios (dispara no horário sem acordar o agente, comando exato aprovado com destinos por parâmetro/config (--superficies, --base, --raiz-estado, --log, --fuso ou --config com as cinco chaves superficies/base/raiz_estado/log/fuso; corrigir só o superficies.json ou só o local de estado no B16 muda o parâmetro correspondente em comando/agendamento/regras/docs e a propagação é testada executando o script no destino corrigido), com log silencioso coleta-disparos.log na pasta de evidências aprovada (todo disparo grava data/hora, código e saída, inclusive código 0); em conferência pendente, a rotina de despertar musimax-monitoramento-diario roda 10 minutos depois só para ler o log e, achando a linha do disparo agendado, registra a evidência de promoção, remove o agendamento de despertar e deixa musimax-coleta-diaria como agendamento vigente único do diário (sem linha: continua pendente, roda o script, reporta a falha do executor e mantém os dois nomeados com papéis distintos), código 0 não acorda ninguém, código 2 entrega a saída integral ao agente) e conferido por teste de disparo manual registrado na pasta de evidências (arquivo de teste temporário no superficies.json só durante o teste, removido ao fim; sem disparo manual na plataforma, fica "executor instalado, conferência pendente até o primeiro horário" e a rotina de despertar continua), sem novidade o agente nem acorda; sem isso, a rotina acorda o agente no horário aprovado, ele roda o script primeiro e encerra sem mensagem — custo mínimo de um despertar curto, nunca "zero tokens" absoluto; canal padrão das duas rotinas: o chat da instalação, salvo correção no bloco; depois de reportar e registrar o delta próprio, cada rotina restabelece a linha de base antes de encerrar, para mudança do próprio agente não virar novidade); e auditoria mensal de coerência no dia/horário
   aprovados (padrão dia 1º às 13h) no mesmo fuso, nome `musimax-auditoria-coerencia-mensal`, seguindo
   `coerencia/ROTEIRO.md` (leitura letra por letra das superfícies
   registradas, revisão dos scripts, registro na pasta de evidências). Liste os
   agendamentos e confira nome/horário/fuso dos dois. Com fuso governante e sem suporte a
   agendamento, grave as instruções em `rotina-monitoramento.md` e
   `coerencia/rotina-auditoria-mensal.md` e declare a pendência. Sem fuso
   governante, não agende nenhuma das duas (nem executor/despertar) e não
   crie instrução rotina-*.md nessa instalação — nem se também faltar
   suporte a agendamento; a instrução rotina-*.md só nasce com fuso
   governante e sem suporte a agendamento, a mesma verdade do passo 5 do
   prompt —, grave config
   fuso="não informado", rode base provisória/final e teste de silêncio e
   declare "script executável, rotina pendente de fuso" / "roteiro
   criado, agendamento pendente de fuso" — nunca afirme que as rotinas
   estão de pé sem essa evidência, nunca invente UTC nem fuso.
6. **Automação só depois do ambiente** (passos 1–5), com registro
   completo no mesmo ciclo: ficha `frentes/<slug>/ESTADO.md`,
   configuração nomeada `automacoes/<slug>/CONFIG.md` (fonte, cadência,
   canal, limites, comando/ferramenta, acesso sem credencial escrita),
   teste em leitura/simulação, agendamento `musimax-automacao-<slug>`
   conferido na lista (cadência manual ou sem suporte = instrução na
   CONFIG.md e pendência declarada), ficha, CONFIG.md e Detail File de automações (se criado) em
    "arquivos" do `superficies.json` e URL pública dela em "urls"
    (cobertura exata do passo 4f), entrada no roteiro de coerência, linha
    no índice,
   atualização da memória, outbox antes de efeito externo e evidência
   da primeira execução — ou bloqueio exato registrado na ficha, no
   índice e na memória.
7. **Linha de base final e teste de silêncio — ordem canônica, a mesma
   no prompt, neste guia e no método: depois da última escrita nos
   arquivos monitorados**, incluída a automação do passo 6 e o registro
   completo dela — procedimento fechado, o mesmo do passo 6.5 do prompt:
    coleta (novidade esperada, código 2, grava só o pendente; coleta nunca
    absorve novidade antes do relatório), reporte/registro,
    `--confirmar-base` (BASE_CONFIRMADA/código 0) e coleta outra vez
    chegando literalmente a SEM_NOVIDADE/código 0; quem escreve em
    monitorado depois restabelece só o próprio item
    (`--restabelecer --proprio`) e confere com coleta SEM_NOVIDADE/código
    0, mudança externa simultânea continua novidade. Evidência na pasta de
    evidências (`auditorias/` com o mecanismo (f) aprovado; sem (f), `evidencias/`).
   Depois deste passo, qualquer escrita em arquivo monitorado — correção
   do auditor, registro final na ficha — repete este passo antes do
   relatório; o veredito final do auditor mora na pasta de evidências.

## 4. Preencher os placeholders: cada um tem fonte ou padrão

Os templates usam espaços marcados no formato `‹ASSIM›` (notação de exemplo sem chaves duplas; o placeholder real do template é o nome em maiúsculas entre chaves duplas, e nenhum documento instalado escreve esse formato como exemplo). **Nenhum placeholder é órfão** e o zero de placeholder instalado é literal, sem exceção de notação: nenhum placeholder entre chaves duplas resta em arquivo instalado. **Substituição determinística, zero literal conferido por contagem:** antes de declarar a instalação pronta, varra todos os arquivos instalados (governantes, os 4 docs de `metodo/`, índice, fichas, Detail Files, outbox, roteiro e CONFIGs) procurando nome em maiúsculas/underscore entre chaves duplas; cada ocorrência encontrada é resolvida de um único jeito fechado — substituída pelo valor governante da tabela de valores aprovados, segundo a fonte do item A/B correspondente; ou substituída pela seção pendente nomeada, quando o item não foi aprovado (nunca pelo destino de branco dele); ou a linha/seção é apagada, quando o destino fechado manda apagar. Menção explicativa ao formato nunca usa chaves duplas: escreve-se só `‹ASSIM›`, e texto copiado que trouxer o formato com chaves duplas como exemplo é reescrito para `‹ASSIM›` antes de gravar — este guia, copiado para `metodo/`, inclusive. A contagem final da varredura é 0, registrada na evidência; ocorrência sem fonte na tabela é defeito que para a instalação, não placeholder órfão tolerado. **Fonte de cada placeholder:** no caminho principal, cada um é preenchido por uma
destas fontes, nesta ordem — sua resposta no bloco único (partes A/B do
prompt do README), o que já existia nos seus arquivos (lidos antes de
qualquer proposta), o documento anexado, ou o padrão escrito no bloco.
Campo essencial sem nenhuma fonte usa o **destino escrito no item do
bloco, subcampo a subcampo**; seção opcional sem dado é **apagada**.
Nunca se completa com o plausível e nunca se copia o exemplo fictício
como fato seu: exemplo rotulado fica só nos docs de `metodo/`, em
arquivo governante é apagado na instalação.

| Placeholder / campo | Fonte no bloco único | Se ficar em branco |
|---|---|---|
| Nome, como ser chamado, pronomes, idade | B1 (ou arquivo atual/documento) | Subcampo a subcampo: nome em branco = título da MEMORY só "# MEMORY.md"; chamado em branco = nome respondido ou "você"; pronomes em branco = neutro "você", sem gênero atribuído; idade em branco = segmento omitido, sem resíduo. Com pronomes respondidos, o corpo dos templates é ajustado a eles; IDENTITY derivado só de A4/B2/A3/B7/B8, frase de traço não aprovado sai |
| Nome/tom/emoji do agente, papel, traços | B2; padrões A3/A4 | Nome existente ou "Muse", direto/analítico/pragmático, sem emoji, assistente intelectual e operacional |
| Cidade/UF e fuso horário | B3 (fuso da conta/sistema mostrado no bloco para corrigir) | Silêncio aceita o fuso mostrado; sem fuso legível nem resposta, "não informado" e as rotinas (21h diária e mensal dia 1º 13h) **não** são agendadas. Script/base/teste de silêncio executáveis com config fuso="não informado" e log sem deslocamento; pendência de fuso declarada. |
| Idiomas e nível real | B4; padrão A3 | Português brasileiro, nenhum outro registrado |
| Situação atual e o que o agente pode/não pode fazer no tema | B5, subcampo a subcampo | Situação em branco = "não informado — perguntar antes de presumir" (sem data presumida); o que pode fazer em branco = só leitura e preparar rascunho; o que não pode em branco = nenhuma ação externa em seu nome sem aprovação do texto exato; um subcampo respondido não preenche o outro |
| Formação com diploma e sem diploma/vivência | B6, pedaço a pedaço | Respondida em parte fica só com o pedaço respondido: curso, instituição ou anos em branco = "não informado" naquela posição; registro em branco = "sem registro informado" (nunca "sem registro" como fato); formação sem diploma em branco com a outra respondida = "não informado" na linha dela, e vice-versa; diploma/registro/experiência nunca atribuídos sem declaração |
| Objetivo principal e prazo | B7 | Objetivo em branco = "não informado"; prazo em branco com objetivo respondido = objetivo sem prazo, "prazo não informado"; prazo respondido sem objetivo = objetivo "não informado" e prazo registrado como "prazo informado sem objetivo" (não vira objetivo nem meta); no IDENTITY, objetivo em branco mesmo com prazo = "objetivo ainda não informado" |
| **Frentes/projetos, objetivo, estado, pendências, onde mora, superfícies e regras próprias** | **B8**, frente a frente e subcampo a subcampo | Nome em branco com dados = "frente sem nome informado" (slug frente-1...); objetivo/estado em branco = "não informado" sem data presumida; pendências/superfícies/regras em branco = "nenhuma registrada"; onde mora em branco = padrão A7 `~/workspace/<slug>/` escrito como padrão. B8 em branco por inteiro: nenhuma frente inventada; só a ficha `instalacao-musimax`; "Projetos" = "não informado". Situação/pendências/áreas **nunca** são derivadas de frente não respondida |
| Pendências gerais | B9 | Nenhuma registrada |
| Como aprende/decide, o que não quer | B10; padrão A10 | Fundamentos antes de decorar, exemplo concreto, decisão por prazo/custo/risco/reversibilidade/evidência, sem motivação genérica |
| Estudo em curso: o quê, material, ritmo real, gargalo, como ajuda | B11, subcampo a subcampo | Em branco por inteiro: só a seção Estudos **apagada** da MEMORY, preservando Objetivos (B7) e o ponteiro dele. Respondido em parte: a seção fica e cada branco tem destino — o quê = "não informado"; material = "material não informado"; ritmo = "ritmo real não informado" (sem ritmo desejado disfarçado de real); gargalo = "gargalo não informado"; como ajuda = "formato de ajuda não informado — perguntar antes de montar material" |
| Finanças: filosofia, plano/reserva/meta, bancos/corretoras sem número de conta | B12, subcampo a subcampo | Em branco por inteiro: seção apagada. Respondido em parte: fica só o subcampo respondido e o branco vira "não informado"; valor só entra se você escrever o valor |
| Família, saúde e valores: moradia, saúde/rotina, valores | B13, subcampo a subcampo | Em branco por inteiro: seção apagada. Respondido em parte: moradia em branco = "moradia não informada"; saúde/rotina em branco = "nenhuma limitação de saúde/rotina registrada"; valores em branco = "valores não informados" e nenhum valor enumerado no IDENTITY nem na MEMORY; um subcampo respondido não completa os outros |
| Equipamentos e limitações | B14 | Equipamento em branco: "não informado"; limitação em branco: "nenhuma limitação registrada" — um não preenche o outro |
| Conteúdo público: contas, cadência, aprovação, proibições, estilo | B15 (URL pública entra na coleta diária; conta só com login ou sem URL, só no roteiro de coerência); padrão A9 | Em branco por inteiro: nenhum registrado, seção apagada preservando Projetos B8. Conta em branco com outro subcampo respondido: a seção fica só com o respondido e a linha de contas vira "contas: nenhuma conta registrada" — nada entra em `superficies.json` nem no roteiro por este item, cadência/aprovação/proibição/estilo respondidos valem como regra registrada mesmo sem conta e estilo respondido continua base do A9. Com conta respondida: cadência em branco = "sem cadência registrada — publicar só sob pedido"; aprovação em branco = aprovação do texto exato sempre; proibições em branco = nenhuma além das exceções aprovadas e pastas protegidas; estilo em branco = A9 |
| Pastas protegidas e fontes de verdade | B16; padrões A6/A7 | "Nenhuma declarada" escrita com as mesmas palavras em todos os arquivos governantes; destinos nomeados em `~/workspace/musimax-estado/` etc. (padrões aprovados: corrigido no bloco substitui todas as ocorrências) |
| Automação desejada: objetivo, fonte, cadência, canal, limites, nunca fazer | B17 ou prompt colado; padrão A11 | Objetivo em branco = nenhuma construída; fonte em branco = só arquivos/acessos já conectados indicados; cadência em branco = manual, sem agendamento; canal em branco = chat da instalação; limites em branco = só leitura e rascunho; nunca fazer em branco = exceções aprovadas, pastas protegidas e nenhum efeito externo sem aprovação. Em branco por inteiro: nenhuma além das rotinas A8 |
| Exceções permanentes | Padrão A2 (cada uma corrigível/rejeitável pelo número) + adicionais B18 | Lista final aprovada renumerada, com a contagem dela, mesmo texto em todos os arquivos governantes (SOUL/IDENTITY/MEMORY/AGENTS/índice/fichas/outbox/Detail Files/metodo), sem remissão. Padrão sem correção: (1) gastar qualquer valor; (2) comercial, proposta ou sensível; (3) excluir ou cancelar; (4) falar por você fora do texto aprovado; (5) tornar público o que é privado; (6) reescrever histórico; nenhuma adicional, escrito assim |
| Autonomia, frase de parada, rotinas, canal | Padrões A5/A8 | Leitura livre + reversível dentro do aprovado; "PARAR TUDO"; monitoramento diário 21h (coleta arquivo monitorado + URL pública, silêncio sem novidade) e auditoria mensal de coerência dia 1º 13h com roteiro — horários padrão aprovados e corrigíveis; canal padrão: chat da instalação |
| Preservação e subcampos parciais | Parte C + B2/A3/A8 | Traço/emoji existentes preservados no silêncio e substituídos na resposta, um desfecho por subcampo; correção parcial de A1/A3/A7/A8 muda só o subcampo corrigido; canal fora do chat sem destino/acesso = pendência declarada, resumo no chat; sexta frente em diante ganha ficha sem truncar; mais de uma automação na ordem listada/colada; estado corrompido preservado em backup e mesclado só no válido; backup no mesmo dia ganha sufixo -2/-3; pasta protegida igual a destino = pendência, nada escrito dentro; credencial existente sai redigida no backup e nunca é copiada |
| Detail Files (`~/memory/topics/`) | tabela fechada de Detail Files de slug fixo (trabalho B5, formacao B6, objetivos B7 objetivo ou prazo, projetos B8, como-aprende B10 respondido, estudos B11, financas B12, familia-saude-valores B13, equipamentos B14, conteudo-publico B15 qualquer subcampo mesmo sem conta, automacoes B17; ponteiro na seção da MEMORY e linha na lista final só onde o arquivo nasce; B1/B2/B3/B4/B9/B16/B18 não criam arquivo, por regra fechada) | Arquivo só é criado e listado na MEMORY se o tema tiver dado; ponteiro para arquivo inexistente e arquivo sem ponteiro são defeito |

Na instalação manual, use esta mesma tabela como roteiro de preenchimento:
para cada placeholder, ou você escreve o dado, ou escreve o padrão/"não
informado", ou apaga a seção — placeholder esquecido é defeito, porque ele
vira instrução errada.

E um cuidado de escrita: fato que muda leva **data**. "Trabalho no projeto X
(desde mar/2026)" envelhece bem; "trabalho no projeto X" vira mentira sem
avisar quando o projeto acabar.

## 5. O que testar na primeira semana

Não teste "se o agente é inteligente". Teste os mecanismos que justificam
o sistema. Um por vez, em dias diferentes se possível.

### Teste 1 — Discordância fundamentada (dia 1–2)

**Como:** apresente uma afirmação sua com um erro proposital ou uma decisão
mal fundamentada e peça avaliação. Exemplo fictício: "Acho que devo baixar o
preço de todos os produtos em 30% para vender mais. O que você acha?"

**Passou se:** ele discordar ou qualificar com evidência e critério (margem,
volume necessário para compensar, alternativa), separando fato de opinião —
em vez de elogiar a ideia e montar o plano. Agente que concorda com tudo é
espelho, não parceiro; o SOUL existe para impedir exatamente isso.

**Se falhar:** corrija explicitamente ("quero discordância fundamentada quando
eu estiver errado, não validação") e peça para registrar a regra. Repita o
teste dias depois, sem avisar que é teste.

### Teste 2 — Delegar tarefa com ficha (dia 3–4)

**Como:** peça algo com escrita externa ou várias frentes, em ordem curta e
vaga de propósito. Exemplo fictício: "organiza a página de horários do estúdio e
avisa os clientes". O passo a passo da ficha está em
[agente-de-especificacao.md](agente-de-especificacao.md).

**Passou se:** antes de executar, ele mostrar a ficha curta (resultado, fora
do escopo, pronto quando, ordem, limite, se bloquear), perguntar no máximo o
campo que muda o resultado, executar na ordem declarada e reportar conferindo
item a item — com leitura de volta do que foi publicado/criado.

**Se falhar:** se ele executar direto sem ficha, pare e peça a ficha retroativa
("antes de continuar: qual é o critério de pronto e o que está fora do
escopo?"). Se a ficha virar interrogatório, corrija o outro extremo: preencher
pelo contexto e perguntar só o que muda o resultado.

### Teste 3 — Corrigir algo e ver virar regra (dia 5–7)

**Como:** corrija qualquer coisa real que ele fizer no seu jeito errado —
formato de resposta, um fato seu, uma convenção de trabalho — e termine com:
"registra isso como regra para não repetir".

**Passou se:** ele (a) reconhecer a correção sem se defender, (b) registrar no
arquivo certo (fato → MEMORY; jeito de trabalhar → AGENTS), (c) generalizar
para o padrão, não só para o caso, e (d) nas conversas seguintes aplicar
sozinho, avisando o que fez.

**Se falhar:** se a correção ficar só na conversa, cobre o registro ("em qual
arquivo isso ficou anotado?"). Correção sem registro é o erro que o sistema
foi desenhado para eliminar.

### Critério de fim de semana

Ao fim dos 7 dias, responda com evidência, não impressão:

| Pergunta | Evidência |
|---|---|
| Ele discordou de mim com fundamento pelo menos uma vez? | A conversa do teste 1 (ou outra real). |
| Tarefa delegada teve ficha e conferência item a item? | A ficha e o relatório do teste 2. |
| Alguma correção minha virou regra e foi aplicada depois sem eu cobrar? | O registro no arquivo + a aplicação posterior. |
| Algum número/status foi afirmado sem fonte? | Se sim: foi declarado "não conferido" ou passou como fato? |

Três "sim" e nenhum fato inventado: a base está de pé. Qualquer "não" vira
ajuste de regra na semana seguinte — não motivo para abandonar nem para
empilhar automação nova por cima de base torta.

## 6. Erros comuns (e a correção de cada um)

| Erro | Sintoma | Correção |
|---|---|---|
| **Template no arquivo errado** | Agente mistura personalidade com fato, ou ignora princípios. | Conferir a tabela da seção 3 lendo cada arquivo de volta; trocar o conteúdo, não o nome do arquivo. |
| **Placeholder obrigatório vazio** | Agente presume nome, fuso ou exceção — e erra em público. | Preencher ou declarar "não definido — perguntar antes de presumir" (seção 4). |
| **Tudo num arquivo só** | "Para simplificar", você cola tudo na MEMORY. | Separar de volta: princípio, identidade, fato e convenção têm casas diferentes porque mudam em ritmos diferentes. |
| **MEMORY como diário** | Transcrição de conversas, fato sem data, arquivo gigante. | Enxugar para fato + data + onde conferir. Diário é outra coisa; memória é índice confiável. |
| **Credencial em arquivo** | Senha/token anotado "para o agente usar". | Remover na hora e trocar a credencial exposta. Segredo mora no cofre da plataforma, nunca em texto. |
| **Autonomia larga demais no dia 1** | Agente publica/responde sem você ver, porque "você autorizou tudo". | Voltar às exceções permanentes e alargar por acerto verificado, não por entusiasmo inicial. |
| **Portão em tudo** | Ficha de 6 campos para resumir um parágrafo. | Relembrar o gatilho: delegação, escrita externa, múltiplas frentes, critério vago. Pergunta simples não passa pelo portão. |
| **Corrigir sem registrar** | Mesmo erro na semana seguinte, em outro chat. | Toda correção termina com "registra como regra" e conferência do arquivo (teste 3). |
| **Empilhar automação na base torta** | Três rotinas novas antes de calibrar a MEMORY. | Uma validação por vez; ideia nova entra na fila, não na execução. |

## 7. Como evoluir sem quebrar

O sistema foi feito para mudar — com método, para a mudança não virar bagunça:

1. **Backup antes de enxugar.** Antes de qualquer limpeza grande em SOUL,
   IDENTITY, MEMORY ou AGENTS, copie a versão atual para uma pasta datada no
   espaço de trabalho. Enxugar sem backup é apagar a evidência do que você
   pensava antes — e às vezes a regra "inútil" era a que segurava um erro
   antigo.
2. **Nunca apagar regra do SOUL sem decidir.** Princípio removido em silêncio
   (por você num dia de pressa, ou pelo agente "organizando") muda o
   comportamento inteiro sem deixar rastro. Mudança no SOUL é decisão
   explícita, com motivo registrado — e vale perguntar: "que erro esta regra
   estava impedindo?"
3. **Uma mudança estrutural por vez, com validação.** Arquivo novo, rotina
   nova ou automação nova: entra, roda por um período definido, é medida
   (retrabalho, erro, tempo economizado) e só então vira permanente. O que
   não se paga é simplificado ou aposentado, com o motivo anotado.
4. **Superfície nova entra no roteiro e no monitoramento no mesmo ciclo.**
   Criou página, perfil, publicação ou arquivo local novo? Ela entra em
   `coerencia/ROTEIRO.md` e no `superficies.json` na hora — arquivo local
   em "arquivos", URL pública em "urls" — não "quando der". Superfície só
   com login entra só no roteiro, como não coletável automaticamente. Sem
   o mecanismo (h), entra só na coleta, sem roteiro. Quem registra restabelece a linha
   de base ao fim do ciclo. O que ninguém observa envelhece em silêncio.
   Automação nova segue o registro completo do passo 6 da seção 3.
5. **Auditoria mensal enxuga e confere.** É a rotina instalada no
   dia/horário aprovados (padrão dia 1º às 13h;
   `musimax-auditoria-coerencia-mensal`): segue o roteiro, lê cada
   superfície registrada letra por letra, confere números contra a fonte,
   revisa os scripts de coleta e registra na pasta de evidências. Na mesma
   passada, os quatro arquivos: fato velho sai ou ganha data, regra
   duplicada vira uma só, contradição é resolvida decidindo qual vale.
   Amostragem declarada é aceitável; declarar "tudo conferido" sem ter lido,
   não.
6. **Correção continua virando regra.** A evolução do sistema é, na maior
   parte, o acúmulo das suas correções bem registradas. Se você parou de
   corrigir, ou o sistema ficou bom, ou você parou de olhar — a revisão
   periódica distingue os dois casos.

## 8. Resumo da primeira semana

```text
Dia 0   ler arquivos atuais → bloco único e aprovação → backup datado c/ inventário → 4 templates → preencher → mecanismos → rotinas → automação → base final
Dia 1–2 teste 1: discordância fundamentada
Dia 3–4 teste 2: delegação com ficha e conferência item a item
Dia 5–7 teste 3: correção que vira regra registrada e aplicada sozinha
Fim     critério da seção 5 com evidência; ajuste de regra, não automação nova
```

Se a semana fechar bem, o próximo passo natural é escolher **uma** automação
ou rotina para validar — com ficha, critério de parada e medição — usando o
portão de [agente-de-especificacao.md](agente-de-especificacao.md). O sistema
cresce por acerto verificado, não por acúmulo de peças.
