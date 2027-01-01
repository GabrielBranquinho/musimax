<!--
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

====================================================================
COMO USAR ESTE TEMPLATE — leia, personalize e apague este bloco
====================================================================
O QUE É: o MEMORY.md é a memória de longo prazo que o agente consulta
para conhecer você: quem você é, como aprende, sua trajetória, trabalho,
objetivos, finanças, família, tecnologia e projetos. Ele guarda o FATO
VIGENTE em forma curta; o detalhe de cada tema mora em arquivos
separados (os Detail Files, explicados no fim).

ONDE COLAR: copie todo o conteúdo abaixo da linha de separação para o
arquivo MEMORY.md da sua instalação do Muse (o arquivo de memória que o
Muse carrega no início de cada conversa). Os arquivos de tema ficam em
~/memory/topics/ (ou na pasta de memória da sua instalação).

COMO PREENCHER (cada placeholder tem fonte ou destino no bloco único da
instalação — README, partes A/B; nenhum fica órfão):
  1. Preencha cada placeholder entre chaves duplas só com: sua resposta no bloco (B1–B18), o que já
     existia nos seus arquivos, o documento anexado ou o padrão A1–A11.
  2. Seção/subseção opcional sem dado (estudo B11, finanças B12,
     família/saúde B13, conteúdo público B15) é APAGADA — só ela. As
     fontes ficam em seções separadas de propósito: objetivo (B7) não
     mora com estudo (B11), projetos (B8) não moram com conteúdo
     público (B15). Apagar B11 nunca apaga B7; apagar B15 nunca apaga
     B8. Ponteiro de Detail File segue a mesma regra: sai só o
     ponteiro do tema sem dado, os demais ficam. Campo essencial sem fonte vira
     "não informado — perguntar antes de presumir". Nunca complete com o
     plausível, nunca copie o exemplo fictício como fato seu.
  3. Mapa dos placeholders descritivos: nome/pronomes/tratamento/idade B1 (sem pronomes respondidos:
     padrão neutro "você", sem gênero atribuído), cidade/fuso B3,
     idiomas B4, situação/tipo de trabalho/o que o agente pode fazer B5,
     formação/trajetória B6+B7, projetos/pendências B8+B9, como aprende B10,
     estudo/como o agente ajuda B11, finanças/contas B12, família/saúde/
     valores B13, equipamentos B14, conteúdo público B15, pastas/fontes
     B16, automações B17 + padrão A8, exceções adicionais B18. Os
     Detail Files têm slug FIXO e determinístico, um por tema:
     trabalho (B5), formacao (B6), objetivos (B7, objetivo ou
     prazo), projetos (B8 com frente respondida), como-aprende (B10
     respondido; em branco vale o A10 sem arquivo), estudos (B11),
     financas (B12), familia-saude-valores (B13), equipamentos
     (B14, equipamento ou limitação), conteudo-publico (B15,
     qualquer subcampo, mesmo sem conta), automacoes (B17 com
     automação construída ou rotina vigente registrada) — sempre
     `~/memory/topics/<slug>.md`, nunca nome inventado na hora.
     Não criam Detail File, por regra fechada: B1/B3/B4 (perfil
     nesta MEMORY), B2 (IDENTITY), B9 (pendências nesta MEMORY e
     nas fichas), B16 (índice), B18 (lista de exceções nos
     governantes). Todo tema coletável tem slug fixo e ponteiro na
     seção correspondente, ou esta regra fechada de não criar. Nascimento: tema com dado cria o
     arquivo e
     a linha/ponteiro no mesmo ciclo; tema sem dado não cria arquivo,
     não ganha linha na lista e a linha "Detalhes em ..." da seção é
     omitida por completo. Saída: se a seção do tema for apagada ou
     o dado sair, ponteiro e linha saem no mesmo ciclo (o arquivo é
     arquivado, não apagado sem decisão sua) — ponteiro para arquivo
     inexistente e arquivo sem ponteiro são defeito. Sem o mecanismo
     (a) aprovado, nenhum Detail File é criado: as linhas de ponteiro
     e a lista final saem, e o detalhe fica resumido nesta MEMORY.
  4. Escreva fato vigente, com data quando o fato muda com o tempo
     (ex.: "trabalho atual (desde 03/2025): ..."). Fato velho sem data
     vira erro silencioso meses depois.
  5. O exemplo preenchido usa uma pessoa INVENTADA ("Marina, 28,
     designer em Curitiba"). É só referência de formato e profundidade:
     nenhum dado dela é real, e nenhum dado seu deve ficar parecido
     com o dela por preguiça de preencher. Este MEMORY é arquivo
     GOVERNANTE: todo trecho "(exemplo fictício)" é apagado na
     instalação, sempre (exemplo rotulado permitido é só nos docs de
     metodo/). Sugestão dentro de placeholder entre chaves duplas é instrução de
     preenchimento, nunca fato: só entra o que você respondeu, o que já
     existia, o documento anexado ou o padrão aprovado.
  6. Subcampo em branco tem destino próprio, item a item no bloco:
     nome em branco = título só "# MEMORY.md"; idade em branco =
     segmento omitido da primeira linha, sem vírgula órfã nem "idade
     não informada" no corpo; frente sem objetivo/estado = "não
     informado", sem pendência/superfície/regra = "nenhuma registrada",
     sem onde mora = padrão A7 escrito como padrão; conteúdo público
     sem cadência = "sem cadência registrada — publicar só sob pedido",
     sem regra de aprovação = aprovação do texto exato sempre;
     automação sem objetivo não é construída, sem cadência é manual,
     sem canal usa o chat da instalação. Um subcampo respondido nunca
     preenche o vizinho em branco. Primeira linha: segmento em branco
     (nome, idade, cidade, idioma) sai junto com a vírgula dele e os
     restantes são unidos por ", " — sem vírgula inicial, dupla ou
     órfã; todos em branco = "Não informado.". Prazo do B7 sem
     objetivo: objetivo "não informado" e prazo registrado como
     "prazo informado sem objetivo: `<prazo>` — não vira objetivo".
     B15 sem conta com outro subcampo respondido: seção fica, contas
     = "nenhuma conta registrada", nada em superficies.json/roteiro.
     Pendência B8/B9: "o que" em branco = "pendência sem descrição
     informada"; dono/aguardando em branco = "não informado"; data/
     desde em branco = "data não informada", sem presumir.
  7. {{EXCECOES_APROVADAS}} é a lista final aprovada (A2/B18 renumerada,
     com a contagem dela), {{CANAL_DAS_ROTINAS}} o canal aprovado
     (padrão: chat da instalação). Caminho e horário citados são padrões
     aprovados: corrigido no bloco, substitui todas as ocorrências.
     Canal fora do chat só com destino e acesso coletados no bloco,
     registrados no índice/CONFIG, nunca como fato de memória.
     Automação vigente registrada aqui tem o registro do ramo da
      tabela fechada do destino da automação, cada peça só com o
      mecanismo dela aprovado: ficha ((a) com destino fixado; sem
      A1, sem (a) ou sem destino fixado, registro reduzido nesta
      MEMORY — CONFIG em `~/workspace/automacoes/<slug>/` e a linha
      única aqui), `automacoes/<slug>/CONFIG.md`,
     agendamento `musimax-automacao-<slug>` conferido ou pendência
     declarada, superficies.json com ficha, CONFIG.md e Detail File
     de automações em "arquivos" e URL pública em "urls" ((c),
     cobertura exata) e roteiro ((h)). Sem (c), a seção de automações
     abaixo não promete monitoramento, script, comando, log nem base;
     sem (h), não promete mensal nem roteiro; sem (a), não promete
     ficha, índice, superficies, roteiro nem Detail File — o texto do
     placeholder é cortado nesses trechos na instalação, nunca copiado
     inteiro com mecanismo rejeitado dentro.

REGRA DO QUE NUNCA ENTRA NESTE ARQUIVO (nem nos Detail Files):
  - Senha, token, chave de API ou qualquer credencial.
  - CPF, RG ou outro documento de identificação completo.
  - Número completo de conta, cartão ou dado bancário.
  - Segredo de terceiro (dado que outra pessoa confiou a você).
  - Endereço residencial completo e telefone, salvo decisão consciente
    sua sabendo que o arquivo é lido pelo agente em toda conversa.
  Credencial se guarda no cofre do Muse/conector aprovado, nunca em
  texto. Se um dado é necessário para uma tarefa, ele entra na tarefa,
  não na memória permanente.

COMO O AGENTE DEVE USAR ESTE ARQUIVO (mantenha esta instrução no topo
do seu MEMORY.md real): fato vigente fica curto aqui; antes de agir
sobre um tema, abrir o Detail File correspondente; registro antigo não
é necessariamente atual; dado ausente se declara e se pergunta, nunca
se completa com o mais plausível.
====================================================================
-->

# MEMORY.md — {{NOME_DO_USUARIO}}

Detalhes em Detail Files (arquivos de tema, listados no fim); abrir o tema antes de agir sobre ele.
Fato vigente fica curto aqui; detalhe, histórico e números-fonte moram no arquivo do tema.

> **Exemplo fictício de preenchimento:** todos os trechos marcados com *(exemplo fictício)*
> descrevem uma pessoa inventada — Marina, 28 anos, designer em Curitiba — e servem só como
> referência de formato. Substitua pelos seus fatos reais e apague a marcação.

- **Fuso horário:** {{FUSO_HORARIO}} (fonte: B3 — fuso mostrado no bloco a partir da conta/sistema e
  aceito, ou respondido; sem fuso governante, "fuso não informado", config fuso="não informado"
  literal, script/base executáveis com log sem deslocamento e as rotinas (diária e mensal, nos
  horários aprovados; padrão 21h e dia 1º 13h) não são agendadas — pendência declarada, nunca UTC
  nem fuso presumido). Com fuso governante, toda rotina, prazo e "amanhã" usa este fuso; sem ele,
  nenhum prazo é convertido por fuso presumido.
- **Frentes ativas:** {{FRENTES_ATIVAS}} (fonte: B8, uma linha por frente com estado e pendência —
  subcampo em branco com o destino do B8; ficha de cada uma em
  `~/workspace/musimax-estado/frentes/<slug>/ESTADO.md` no local aprovado; sem frente respondida,
  "não informado" e nenhuma frente inventada).

## Quem é e como aprende

{{NOME}}, {{IDADE_OU_ANO_DE_NASCIMENTO}}, {{CIDADE_E_ESTADO}}, {{IDIOMA_PRINCIPAL}}.
{{IDIOMAS_ADICIONAIS_E_NIVEL_REAL — nunca acima do que você sustenta numa conversa ou prova}}.

{{COMO_VOCE_APRENDE_E_DECIDE: fundamentos antes de decorar ou prática antes de teoria? Que tipo de
explicação funciona (exemplo concreto, hierarquia visual, exercício com gabarito)? Como você decide
(prazos, custos, risco, reversibilidade, evidência)? O que você não quer do agente (tratamento
infantilizado, motivação genérica, elogio automático)?}}

*(Exemplo fictício: Marina, 28, designer em Curitiba/PR. Português brasileiro; inglês intermediário,
boa leitura técnica — nunca afirmar acima disso. Aprende por exemplo concreto primeiro, teoria
depois; decide por custo, prazo e reversibilidade; discordância fundamentada é bem-vinda; sem
tratamento motivacional.)*

Detalhes em `~/memory/topics/como-aprende.md` (linha só existe se B10 tiver sido respondido e o
arquivo tiver sido criado; B10 em branco vale o A10 sem arquivo — omita esta linha).


## Formação e trajetória

{{FORMACAO_COM_DIPLOMA: curso, instituição, anos, registro profissional se houver — só o que você
pode provar com documento}}.

{{FORMACAO_SEM_DIPLOMA_E_VIVENCIA: cursos livres, prática, experiência observacional — rotulada como
o que é. Nunca atribuir diploma, registro ou experiência operacional que você não tem; o agente
repete o que está aqui em currículo, perfil e conversa com terceiro.}}

{{TRAJETORIA_EM_UMA_OU_DUAS_FRASES: fonte B5 (situação) + B6 (formação) + B7 (objetivo) — de onde
veio, para onde está indo, só com o que essas fontes disserem; as três em branco e sem fonte = esta
linha vira "Trajetória: não informado", sem frase de transição inventada.}}

Detalhes em `~/memory/topics/formacao.md` (linha só existe se B6 tiver dado e o arquivo tiver sido
criado; sem dado, omita esta linha).


*(Exemplo fictício: Bacharelado em Design Gráfico (universidade fictícia, 2016–2020). Formação em
motion design por cursos livres e prática em projetos próprios, sem diploma na área — não atribuir
especialização formal. Trajetória: agência por 4 anos, estúdio próprio desde 2024.)*

## Trabalho

{{SITUACAO_ATUAL_COM_DATA: cargo/função, onde, desde quando; ou "em transição desde a data
declarada, buscando o tipo de trabalho declarado"}}.

{{O_QUE_O_AGENTE_PODE_E_NAO_PODE_FAZER_NESTE_TEMA — fonte: B5 do bloco único; em branco, vale o
padrão escrito aqui: só leitura e preparar rascunho; nenhuma ação externa em seu nome sem aprovação
do texto exato; formulário só com dado factual conhecido; pergunta subjetiva, teste ou dado sensível
vira pergunta para você, nunca invenção.}}

{{PENDENCIAS_VIGENTES_COM_DATA: fonte B8 (pendências das frentes de trabalho) + B9 (pendências
gerais) — o que está aberto, aguardando quem, desde quando; as duas em branco e sem fonte =
"Pendências: nenhuma registrada". Pendência resolvida sai daqui no mesmo ciclo em que resolve.}}

Detalhes em `~/memory/topics/trabalho.md` (linha só existe se B5 tiver dado e o arquivo tiver sido
criado; sem dado, omita esta linha).

*(Exemplo fictício: Estúdio próprio de identidade visual (desde 01/2024), 3 clientes recorrentes.
Agente pode pesquisar referências e montar propostas; preço e prazo quem fecha é Marina; nenhum
e-mail a cliente sai sem aprovação do texto. Pendência: proposta para cliente fictício enviada em
02/2026, aguardando retorno.)*

## Objetivos

{{OBJETIVO_PRINCIPAL_E_PRAZO: o que você quer alcançar e até quando, em uma frase verificável.
Fonte: B7. Esta seção NÃO é apagada quando o estudo (B11) está em branco. Prazo respondido sem
objetivo: objetivo "não informado" e "prazo informado sem objetivo: `<prazo>` — não vira objetivo
nem meta"; objetivo respondido sem prazo: "prazo não informado".}}

Detalhes em `~/memory/topics/objetivos.md` (linha só existe se objetivo ou prazo tiver dado e o
arquivo tiver sido criado; os dois em branco, omita esta linha).

*(Exemplo fictício: Objetivo: dobrar a receita recorrente do estúdio até 12/2026 sem contratar.)*

## Estudos

> Subseção de fonte única (B11): se B11 estiver em branco, apague ESTA seção inteira — e só ela. A
> seção Objetivos (B7) acima e o ponteiro dela ficam.

{{ESTUDO_EM_CURSO: o que está estudando, com que material, em que ritmo real (não o ritmo desejado),
e onde está o gargalo conhecido.}}

{{COMO_O_AGENTE_AJUDA: material pronto para executar, plano, exercícios com gabarito, revisão
espaçada — o formato que funciona para você, declarado aqui para ele não improvisar outro.}}

Detalhes em `~/memory/topics/estudos.md` (ponteiro só existe se B11 tiver dado e o arquivo tiver
sido criado; B11 em branco apaga esta seção e este ponteiro, preservando Objetivos/B7 e o ponteiro
de objetivos na lista final, se criado).

*(Exemplo fictício: Estudo: precificação e vendas para criativos, 3 blocos de 1h por semana; gargalo
é constância, não material. Agente entrega material pronto por subtema, com exercício e gabarito;
Marina só abre, lê e executa.)*

## Finanças

{{FILOSOFIA_EM_UMA_FRASE: ex.: patrimônio com planejamento, controle de risco e disciplina;
diversificação de longo prazo, sem especulação.}}

{{PLANO_VIGENTE_RESUMIDO: reserva de emergência (meta e onde), ordem de prioridades depois dela,
dívidas e parcelas relevantes — valores só se você decidir registrá-los; sem valor registrado, o
agente deve pedir o número antes de fechar qualquer alocação, nunca chutar.}}

{{CONTAS_E_INSTRUMENTOS_SEM_NUMERO: bancos/corretoras que você usa e para quê. Nunca número de
conta, cartão ou senha (ver regra no topo).}}

Detalhes em `~/memory/topics/financas.md` (linha só existe se B12 tiver dado e o arquivo tiver sido
criado; sem dado, omita esta linha).

*(Exemplo fictício: Filosofia: reserva primeiro, depois diversificar; nada de especulação. Meta de
reserva: 6 meses de custo fixo em Tesouro Selic; depois, carteira diversificada de longo prazo.
Contas: um banco digital para uso diário, uma corretora para investimentos. Valores atuais não
registrados — pedir antes de recomendar alocação.)*

## Família e saúde

> Seção com cautela: registre só o que muda o comportamento do agente (contexto de moradia, limite
> de rotina, tema que exige delicadeza). Detalhe médico, dado de familiar e assunto sensível só
> entram com pertinência direta e decisão consciente sua — e mesmo assim, no mínimo necessário.

{{CONTEXTO_FAMILIAR_QUE_IMPORTA: com quem mora, dependências e vínculos que afetam decisões e
rotina.}}

{{SAUDE_E_ROTINA_NO_NIVEL_NECESSARIO: exercício, sono, restrições que o agente deve respeitar ao
planejar; condição de saúde só se você quiser que ele a considere, e com a instrução de quando pode
ser mencionada.}}

{{VALORES_E_CONVICCOES: o que o agente deve respeitar como contexto — nunca usar como alavanca para
pressionar você.}}

Detalhes em `~/memory/topics/familia-saude-valores.md` (linha só existe se B13 tiver dado em
qualquer subcampo e o arquivo tiver sido criado; B13 em branco apaga esta seção e este ponteiro).


*(Exemplo fictício: Mora sozinha em Curitiba; família em outra cidade, visita mensal. Treina 3x por
semana de manhã; não marcar compromisso nesse horário sem perguntar. Nenhum detalhe de saúde
registrado além da rotina de treino e sono.)*

## Tecnologia, automações e limites

{{EQUIPAMENTOS_RELEVANTES: computador, celular e limitações que afetam o que o agente pode propor.}}

{{AUTOMACOES_E_ROTINAS_VIGENTES: fonte B17 + padrão A8, só trechos de mecanismo aprovado ((c)
monitoramento/script/base, (h) mensal/roteiro, (a) ficha/índice/superficies/Detail File; rejeitado
sai do texto) — monitoramento diário no horário aprovado (padrão 21h) no fuso acima (ramo sem
Python/shell nomeado: sem `python3`/shell para o comando exato, coleta/base/silêncio não executados
nem alegados, pendência nomeada nesta seção e no índice/ficha/relatório, rotina diária acorda o
agente sem alegar `SEM_NOVIDADE`) (agendamento musimax-monitoramento-diario; script de coleta no
local de estado aprovado primeiro, coletando arquivo local e URL pública sem credencial; decisão
pelo código de saída — 0 silêncio para a pessoa, 2 novidade/falha vira uma mensagem com resumo do
dia junto; canal aprovado (placeholder próprio logo após este bloco); comando exato do script com
destinos aprovados por parâmetro/config (--superficies, --base, --raiz-estado, --log, --fuso ou
--config com as cinco chaves superficies/base/raiz_estado/log/fuso; destino corrigido no B16 muda o
parâmetro e é testado executando no destino novo); todo disparo grava linha no log silencioso
coleta-disparos.log na pasta de evidências (data/hora, código, saída, inclusive código 0); modo
registrado: executor agendado musimax-coleta-diaria conferido por teste (dispara no horário sem
acordar o agente, comando exato do script, código 0 não acorda ninguém, código 2 entrega a saída
integral ao agente) ou "executor instalado, conferência pendente" com a rotina de despertar
musimax-monitoramento-diario rodando 10 minutos depois só para ler o log e, achando a linha do
disparo agendado, registrar a evidência de promoção, remover o agendamento de despertar e deixar
musimax-coleta-diaria como agendamento vigente único do diário (sem linha: continua pendente, roda o
script e reporta a falha do executor), ou despertar curto no horário sem mensagem quando não há
novidade — nunca "zero tokens" absoluto; depois de reportar e registrar o delta próprio, a rotina
restabelece a linha de base antes de encerrar, para mudança do próprio agente não virar novidade) e
auditoria mensal de coerência no dia/horário aprovados (padrão dia 1º às 13h) (agendamento
musimax-auditoria-coerencia-mensal, roteiro em ~/workspace/musimax-estado/coerencia/ROTEIRO.md,
registro na pasta de evidências — auditorias/ com (f) aprovado, evidencias/ sem (f)); superfície só
com login não é coletada pelo script, fica no roteiro para leitura na auditoria mensal; mais a
automação de B17 se construída, com evidência na ficha dela ((a); sem (a), evidência registrada
nesta MEMORY junto do CONFIG.md reduzido) e ficha, CONFIG.md e Detail File de automações em
"arquivos" do superficies.json ((c), cobertura exata); rotina/automação pendente ou bloqueada se
declara com o bloqueio exato, nunca como de pé; sem fuso governante, monitoramento é "script
executável, rotina pendente de fuso", mensal é "roteiro criado, agendamento pendente de fuso" e
automação dependente desse fuso não é agendada.}} Canal aprovado das rotinas: {{CANAL_DAS_ROTINAS}}
(padrão: chat da instalação; canal corrigido no B17/A8 substitui em todas as ocorrências).

Limites permanentes — sempre decisão sua, exceções permanentes aprovadas: {{EXCECOES_APROVADAS}}
(padrão sem correção: (1) gastar qualquer valor; (2) comercial, proposta ou sensível; (3) excluir ou
cancelar; (4) falar por você fora do texto aprovado; (5) tornar público o que é privado; (6)
reescrever histórico — instrução de preenchimento, não texto instalado: na instalação esta
parentética inteira sai sempre, aprovada, corrigida ou rejeitada qualquer exceção; fica só a lista
final renumerada com a contagem dela, e exceção rejeitada/corrigida nunca sobrevive aqui nem como
exemplo). Adicionais: {{EXCECOES_ADICIONAIS}} ("nenhuma adicional" só com A2 aprovado e B18 aprovado
em branco (sem A2 ou B18 não aprovado: seção pendente nomeada, nunca essa frase), escrito assim).
Pastas protegidas: {{PASTAS_PROTEGIDAS}} ("nenhuma declarada" só com os dois explícitos: A6 aprovado
e B16 aprovado em branco (um só dos dois, ou qualquer um não aprovado: seção pendente nomeada, nunca
essa frase) (não aprovado: seção pendente nomeada), escrito assim). O mesmo texto em todos os
arquivos governantes, sem remissão no lugar do texto. Frase de parada: "{{FRASE_DE_PARADA}}"
(instrução de preenchimento, não texto instalado: esta parentética inteira sai sempre na instalação,
qualquer que seja a frase aprovada — padrão, corrigida ou equivalente de outro idioma; fica só a
frase final entre aspas, e nenhuma frase de outro idioma sobrevive aqui nem como exemplo) suspende
execuções e agendamentos, inclusive executor, vigia e automações.

{{FONTES_DE_VERDADE: onde mora cada tipo de informação — código, arquivos, gestão, registros,
entrada. Divergência entre fontes se resolve pela fonte única e é sinalizada.}}

Detalhes em `~/memory/topics/equipamentos.md` (linha só existe se B14 tiver dado — equipamento ou
limitação — e o arquivo tiver sido criado; sem dado, omita esta linha).


Detalhes em `~/memory/topics/automacoes.md` (linha só existe se houver automação construída ou
rotina vigente registrada e o arquivo tiver sido criado; senão, omita esta linha).

*(Exemplo fictício: Notebook com 16 GB de RAM; celular Android. Rotinas: resumo semanal de clientes
às segundas; backup dos arquivos do estúdio aos domingos. Limites: nunca gastar, nunca responder
cliente sem aprovação, nunca apagar arquivo de projeto. "PARAR TUDO" suspende as rotinas.)*

## Projetos

{{PROJETOS_ATIVOS: nome, objetivo em uma frase, estado atual com data, onde fica o registro
(repositório, pasta, espaço). Projeto encerrado sai daqui ou vira uma linha de histórico no Detail
File.}}

Detalhes em `~/memory/topics/projetos.md` (linha só existe se B8 tiver frente respondida e o arquivo
tiver sido criado; sem frente, omita esta linha).

*(Exemplo fictício: Projeto ativo: portfólio novo do estúdio, em construção desde 01/2026, registro
no repositório fictício do estúdio.)*

## Conteúdo público

> Subseção de fonte única (B15): se B15 estiver em branco, apague ESTA seção inteira — e só ela. A
> seção Projetos (B8) acima e o ponteiro dela ficam.

{{CONTEUDO_PUBLICO_SE_HOUVER: contas, cadência, regras de aprovação antes de publicar, o que nunca
aparece (rosto, endereço, dado pessoal). Publicação em seu nome só após aprovação do texto/peça
exatos, salvo autonomia registrada por escrito. Conta em branco com outro subcampo respondido: seção
fica só com o respondido, contas = "nenhuma conta registrada", nada entra em superficies.json nem no
roteiro por este item.}}

Detalhes em `~/memory/topics/conteudo-publico.md` (linha só existe se B15 tiver dado em qualquer
subcampo — mesmo sem conta — e o arquivo tiver sido criado; B15 em branco apaga esta seção e este
ponteiro, preservando Projetos/B8).

*(Exemplo fictício: Conteúdo: perfil profissional com 2 publicações por semana; toda publicação
passa por aprovação da Marina antes de sair; nada de bastidor com dado de cliente.)*

## Detail Files

Detail Files são os arquivos de tema que guardam o detalhe que não cabe — e não deve caber — neste
arquivo. A lógica é simples:

- **MEMORY.md guarda o fato vigente, curto.** É lido em toda conversa; se ele inchar, custa contexto
  e esconde o essencial.
- **O arquivo do tema guarda o detalhe:** histórico, números-fonte, decisões e o porquê delas,
  pendências com data, regras completas daquele assunto.
- **Antes de agir sobre um tema, o agente abre o arquivo do tema.** O MEMORY.md aponta; o tema
  fundamenta.
- **Fato que muda mora num lugar só.** Mudou o fato vigente: atualiza o MEMORY.md e o tema no mesmo
  ciclo. Duas versões do mesmo fato em lugares diferentes viram divergência silenciosa.
- **Tema novo ganha arquivo novo** quando o detalhe passa de algumas linhas; tema encerrado é
  arquivado, não apagado sem decisão sua.
- **Na instalação, Detail File só é criado para tema com dado respondido, pela tabela fechada de
  slugs fixos** (trabalho, formacao, objetivos, projetos, como-aprende, estudos, financas,
  familia-saude-valores, equipamentos, conteudo-publico, automacoes), em
  `~/memory/topics/<slug>.md`, e a lista abaixo só inclui arquivo criado de verdade — ponteiro para
  arquivo inexistente é defeito. Tema sem dado não ganha arquivo nem linha na lista.

Estrutura sugerida (crie e liste só os temas com dado; apague da lista os demais):

- `~/memory/topics/trabalho.md` — trabalho (B5), clientes/candidaturas, pendências e regras de
  contato com terceiros; abrir antes de proposta, candidatura ou mensagem em seu nome.
- `~/memory/topics/formacao.md` — formação com e sem diploma (B6); abrir antes de currículo, perfil
  ou afirmação de credencial.
- `~/memory/topics/objetivos.md` — objetivo principal e prazo (B7), inclusive prazo informado sem
  objetivo; sobrevive mesmo se Estudos (B11) for apagada.
- `~/memory/topics/projetos.md` — projetos ativos (B8), estado e histórico; abrir antes de mexer em
  projeto ou publicar conteúdo.
- `~/memory/topics/como-aprende.md` — como aprende e decide (B10 respondido); B10 em branco não cria
  este arquivo, vale o A10.
- `~/memory/topics/estudos.md` — plano de estudo (B11), material e gargalos; abrir antes de montar
  plano ou recomendar material. B11 em branco: esta linha e a seção Estudos saem, a de objetivos
  fica.
- `~/memory/topics/financas.md` — plano, metas e decisões financeiras com data (B12); abrir antes de
  qualquer recomendação de alocação.
- `~/memory/topics/familia-saude-valores.md` — família, saúde e valores (B13), só o que muda o
  comportamento do agente.
- `~/memory/topics/equipamentos.md` — equipamentos e limitações (B14).
- `~/memory/topics/conteudo-publico.md` — conteúdo público (B15), contas ou regras mesmo sem conta
  registrada.
- `~/memory/topics/automacoes.md` — automações, rotinas, conectores e limites (B17/A8); abrir antes
  de criar ou alterar automação.
- Não criam arquivo, por regra fechada: B1/B3/B4 (perfil nesta MEMORY), B2 (IDENTITY), B9
  (pendências nesta MEMORY/fichas), B16 (índice), B18 (exceções nos governantes).

*(Exemplo fictício: `~/memory/topics/estudio-e-clientes.md`, `~/memory/topics/estudos.md`,
`~/memory/topics/financas.md`, `~/memory/topics/automacoes.md`, `~/memory/topics/projetos.md`.)*
