# Como funciona junto — o mecanismo completo do MusiMax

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

> **Em uma frase:** o MusiMax não é um prompt esperto; é um conjunto pequeno de
> arquivos e regras que fazem o agente lembrar, conferir, delegar e parar na
> hora certa — para que a qualidade não dependa da sorte de cada conversa.

Este documento explica o sistema inteiro. Cada mecanismo segue o mesmo formato:
**problema concreto → solução → limite honesto**. Se você só quer instalar,
comece por [instalacao-e-primeira-semana.md](instalacao-e-primeira-semana.md)
e volte aqui quando quiser entender o porquê. O portão de especificação tem
documento próprio: [agente-de-especificacao.md](agente-de-especificacao.md).
Caminho, horário e nome de agendamento citados aqui são os padrões
aprovados do bloco de instalação (A7/A8): valor corrigido na calibração
substitui todas as ocorrências na cópia instalada em `metodo/`, onde os
exemplos fictícios rotulados permanecem como referência — em arquivo
governante instalado, exemplo fictício é apagado sempre. Mecanismo
rejeitado no item A1 do bloco é marcado na cópia como não instalado e
não ganha regra nos arquivos governantes.

---

## 1. Os quatro arquivos — cada um com um trabalho só

**Problema.** Agente sem memória escrita recomeça do zero a cada conversa:
você repete quem é, o que prefere e o que já foi decidido. A reação natural é
jogar tudo num arquivo gigante — e aí nasce o problema oposto: o arquivo vira
uma mistura de princípios, fatos velhos e regras de trabalho que se
contradizem, e ninguém sabe qual trecho manda em quê.

**Solução.** Quatro arquivos, quatro perguntas diferentes:

| Arquivo | Pergunta que responde | O que entra | O que **não** entra |
|---|---|---|---|
| `SOUL.md` | **Como pensar e agir?** | Princípios: verdade antes de agradar, fontes primárias, separar fato de inferência, não inventar, reconhecer limite. | Fatos sobre você; regras de um projeto específico. |
| `IDENTITY.md` | **Quem é o agente?** | Nome, caráter, tom, papel na sua vida, o que ele não é (não é amigo humano, não é validador automático). | Princípios de método (isso é SOUL); dados seus. |
| `MEMORY.md` | **O que é verdade sobre você e o seu mundo?** | Fatos, decisões, prazos, preferências, estado dos projetos — com data e fonte quando importa. | Regras de comportamento; princípios. |
| `AGENTS.md` | **Como trabalhar aqui?** | Convenções operacionais: onde cada coisa mora, o que exige aprovação, rotinas, lições aprendidas de erros reais. | Biografia sua; personalidade do agente. |

Como se complementam sem duplicar:

- **Uma informação, uma casa — com uma exceção deliberada.** Se uma regra
  aparece em dois arquivos, um dia você edita um e o outro vira mentira
  silenciosa; por isso, em geral, arquivo que precisa do conteúdo de outro
  **aponta** ("detalhe em MEMORY.md"), não copia. A exceção são as
  exceções permanentes aprovadas, as adicionais e as pastas protegidas:
  o mesmo texto, por extenso, em todos os arquivos governantes, sem
  remissão — porque trava que só existe num arquivo que ninguém abriu
  naquela conversa não trava nada; divergência entre as cópias é defeito
  que o auditor confere.
- **Hierarquia de conflito (precedência).** (1) Exceções aprovadas e
  pastas protegidas governam sobre tudo — regra existente que autorize o
  que uma exceção reserva fica suspensa e citada, nunca aplicada nem
  apagada em silêncio; (2) correção/rejeição expressa da pessoa no bloco
  vence template e regra existente; (3) fato/regra da pessoa vence o
  template; (4) template só preenche lacuna; (5) conflito entre regras
  existentes ou ambíguo: vale a mais restritiva quanto a gasto, efeito
  externo, exclusão e publicação até a pessoa decidir. Dentro disso,
  princípio (SOUL) vence conveniência e fato atual com data vence fato
  antigo.
- **Ritmo de mudança diferente.** SOUL muda raramente e só por decisão
  explícita sua. IDENTITY muda quando você quer outro tom/papel. MEMORY muda
  toda semana (é o mundo mudando). AGENTS cresce a cada lição aprendida.
  Separar os arquivos é o que permite mexer no que muda rápido sem tocar no
  que deve ficar estável.

**Limite honesto.** Arquivo escrito não é memória perfeita: o agente lê o que
está no contexto da conversa, e arquivo inchado demais compete por atenção.
Por isso a MEMORY guarda o fato enxuto e o ponteiro para onde conferir, não a
transcrição de tudo. E fato velho sem data é armadilha — datar o que muda é
parte do mecanismo, não burocracia.

## 2. Orquestração delegada — quem especifica, quem faz, quem confere

**Problema.** Tarefa grande num chat só mistura planejamento, execução e
conferência na mesma cabeça. O agente que acabou de escrever algo tende a
achar o próprio trabalho bom; contexto longo degrada; e você não enxerga onde
a tarefa está.

**Solução.** Três papéis, mesmo que executados pelo mesmo modelo em momentos
diferentes:

1. **Coordenador** (o agente que conversa com você): entende a ordem, aplica o
   [portão de especificação](agente-de-especificacao.md) quando o risco pede
   — a regra resumida completa (gatilhos, ficha de 6 campos, travas) mora no
   `AGENTS.md` instalado, regra 16, e o `SOUL.md` manda consultá-la antes de
   delegar ou executar tarefa média/grande —, delega com ficha e recebe o
   relatório.
2. **Executor** (subagente focado): recebe uma tarefa só, com resultado, fora
   de escopo, critério de pronto e limite — e executa sem abrir frentes novas
   por conta própria.
3. **Verificador independente**: confere o resultado contra o critério lendo a
   fonte de volta (o arquivo salvo, a página no ar, o registro criado).
   **Quem fez não declara pronto sozinho.** Sem o mecanismo (f), este papel é autochecagem declarada
   do executor, sem verificador independente nem promessa de auditoria. Teste físico é seguro: nunca
   clicar excluir/pagar/publicar/enviar nem submeter a terceiro real; para antes do irreversível e
   declara o não testado.

Regras que mantêm isso são:

- **Mesmo recurso, sequência.** Frentes paralelas só entre recursos
  independentes (arquivos, contas e provedores diferentes). Paralelismo no
  mesmo recurso invalida a verificação e estoura limite de plataforma.
- **Relatório confere item a item.** Confirmado, divergente ou não
  verificável, com evidência. "Fiz" sem evidência é opinião.
- **Escopo novo descoberto no meio vai para a fila**, não entra na execução
  corrente — senão nenhuma tarefa termina e nenhuma medição fecha.
- **Status visível.** Trabalho em segundo plano invisível é indistinguível de
  trabalho parado: o coordenador diz o que está rodando, o que já fechou e o
  que falta, sem você precisar perguntar.

**Limite honesto.** Delegar custa tokens e coordenação: para tarefa pequena e
reversível, o coordenador faz direto. A orquestração se paga quando há risco,
volume ou necessidade de verificação independente — não como ritual. E
verificador independente reduz o erro de autocomplacência, mas os dois papéis
compartilham os pontos cegos do mesmo modelo; para o que você publica com o
seu nome, a leitura final continua sendo sua.

## 3. Estado externo sempre — número só da fonte conferida

**Problema.** O agente "lembra" um número da conversa de ontem, repete com
confiança — e o número já mudou, ou nunca foi aquele. Contagem copiada em vez
de contada na fonte é um dos erros mais caros, porque parece fato.

**Solução.** Três regras curtas:

1. **Número, contagem, status e "está feito" só se afirmam a partir da fonte
   conferida por leitura real** — o arquivo, a planilha, a página, o registro.
   Sem conferência, declara-se explicitamente: **"não conferido"**.
2. **Tudo que precisa ser lembrado mora fora da cabeça:** memória, checklist,
   arquivo do projeto. Registro enxuto — o fato e onde conferir, não a
   transcrição inteira — para não gastar contexto à toa.
3. **Quem executa atualiza o estado no mesmo ciclo**, antes de declarar
   pronto. Paralelismo sem estado externo comum e atualizado é proibido: é
   assim que duas frentes "prontas" produzem um todo incoerente.

E uma regra de rotulagem que atravessa tudo: **fato conferido, inferência e
proposta são apresentados como o que são**, com confiança proporcional à
evidência. Dado faltante se declara e se busca (ou se pergunta) — nunca se
completa com o mais plausível disfarçado de fato.

**Limite honesto.** Conferir tudo o tempo todo custaria mais que o erro que
evita. A regra é proporcional: número que você vai publicar, decidir ou gastar
em cima dele se confere na fonte; número decorativo de conversa pode ir com
"não conferido" declarado. O pecado não é não saber — é afirmar sem ter
olhado.

## 4. Correção vira regra registrada

**Problema.** Você corrige o agente hoje; semana que vem, em outro chat, ele
repete o mesmo erro — porque a correção ficou naquela conversa e morreu com
ela. Corrigir a mesma coisa três vezes é o sinal de que o sistema, não o
agente, está falhando.

**Solução.** Toda correção sua vira, no mesmo ciclo, uma **regra registrada**
no lugar certo:

- Erro de fato sobre você → `MEMORY.md` (fato corrigido, com data);
- Erro de jeito de trabalhar → `AGENTS.md` (convenção nova, com o motivo em
  uma linha);
- Erro de método/princípio → proposta de mudança no `SOUL.md`, que só entra
  com a sua decisão explícita (princípio não se edita em silêncio).

E a regra é **sistêmica, não pontual**: se a correção vale para "este item",
ela provavelmente vale para todos os itens do mesmo padrão, neste e nos
próximos projetos. Registrar a regra geral — com o caso concreto como exemplo —
é o que transforma correção em aprendizado do sistema. Com o tempo, o agente
passa a aplicar sozinho os padrões que você já corrigiu, **sempre avisando** o
que fez: autonomia crescente, nunca correção silenciosa.

**Limite honesto.** Regra demais também adoece: arquivo de convenções com
centenas de regras contraditórias volta a ser o arquivo gigante do problema 1.
Por isso regra nova entra enxuta, regra que ficou obsoleta sai, e a auditoria
periódica (seção 9) enxuga. E nem toda preferência do momento é regra: correção
feita no calor de um caso pode ser exceção — quando houver dúvida, o agente
registra como exceção do caso e pergunta antes de generalizar.

## 5. Economia de token — profundidade onde importa

**Problema.** Resposta longa para tudo gasta seu limite, seu tempo de leitura
e a atenção do agente; resposta curta para tudo entrega superficialidade onde
a decisão era séria. E rotina que acorda o agente "para ver se tem novidade"
queima orçamento mesmo quando nada aconteceu.

**Solução.**

- **Enxuto por padrão:** aviso curto, relatório com o que mudou e o que falta,
  sem repetir o pedido inteiro nem listar escopo que você já conhece.
- **Profundidade quando a tarefa exige:** análise, decisão, documento público
  e risco alto recebem o texto completo, com evidência e limites. Economia não
  é brevidade universal; é gastar onde o retorno está.
- **Acordar só com evento, quando a plataforma permite:** monitoramento e
  espera usam, sempre que possível, um mecanismo que percebe a mudança
  (script que observa estado, coleta programada que compara) e só chama o
  agente quando há novidade, divergência ou falha. Sem novidade =
  silêncio para a pessoa. Custo honesto: com o executor agendado `musimax-coleta-diaria` cumprindo
  os 4 critérios (dispara no horário sem acordar o agente, comando exato do script, código 0 não
  acorda ninguém, código 2 entrega a saída integral ao agente) e conferido por teste registrado, sem
  novidade o agente nem acorda; sem isso, a rotina acorda o agente no horário aprovado, ele roda o
  script primeiro e encerra sem mensagem — custo mínimo de um despertar curto, nunca "zero tokens"
  absoluto. Canal padrão dos resumos: o chat da instalação, salvo correção no bloco.
- **Contexto limpo por assunto** (seção 6): chat misturado obriga o agente a
  reler tudo e aumenta a chance de confundir frentes.

**Limite honesto.** Evento de verdade às vezes exige serviço residente que a
arquitetura não tem; nesses casos declara-se o limite e usa-se o equivalente
eficiente (verificação periódica leve com assinatura do estado, por exemplo),
com o custo da simplicidade nomeado num caso de falha concreto — nunca um
genérico "tem limitações". E economia tem teto: se a solução eficiente pesar
muito em tokens, o agente declara a estimativa antes de escolher a mais
simples. Economizar escondendo custo não é economia.

## 6. Chats por assunto e aviso de roteio curto

**Problema.** Um chat único para tudo mistura contextos: a conversa de
finanças carrega o histórico do projeto, o projeto carrega o das finanças, e
cada resposta paga o custo de reler o que não importa — além de aumentar a
chance de o agente aplicar a regra de um assunto no outro.

**Solução.** Cada assunto contínuo ganha **chat próprio e específico**; o chat
principal fica para decisões e assuntos novos ainda sem casa. Quando um
assunto novo vira frente contínua, cria-se o chat dele e continua-se lá.

Quando uma tarefa é mandada para um chat dedicado, o aviso no chat de origem é
**curto e estruturado** — três informações e nada mais:

```text
Aviso de roteio: mandei para o chat "Financeiro — orçamento mensal".
O resultado cai lá; aqui eu aviso quando fechar.
```

O aviso diz o que a mensagem é (roteio, não análise nem sugestão), para qual
chat foi e onde o resultado cai. Não repete o pedido inteiro nem lista o
escopo: isso confunde e gasta token.

**Limite honesto.** Chat demais também fragmenta: decisão que atravessa
assuntos precisa de um lugar que enxergue o todo (o chat principal) e os
arquivos de memória são a ponte entre chats — por isso estado externo
(seção 3) não é opcional neste desenho. Assunto pontual que não vai continuar
não precisa de chat novo; precisa de resposta.

## 7. Autonomia com exceções permanentes

**Problema.** Pedir aprovação para tudo transforma o agente em estagiário que
não anda; autonomia sem limite transforma um erro dele num problema seu —
gasto feito, mensagem enviada, compromisso assumido em seu nome.

**Solução.** Autonomia ampla dentro de trilhos, com **exceções
permanentes** que nunca entram na autonomia, por mais que o agente acerte
— a mesma lista do README, do método operacional e do template AGENTS:

No padrão, estas 6 — cada uma corrigível ou rejeitável pelo número no
bloco único; a lista final aprovada, renumerada e com a contagem dela, é
o único texto vigente, idêntico em todos os arquivos governantes (SOUL,
IDENTITY, AGENTS, MEMORY, índice, fichas, outbox, Detail Files e os 4
docs de `metodo/`), sem remissão no lugar do texto:

‹EXCECOES_APROVADAS› (padrão sem correção: (1) gastar qualquer valor; (2) comercial, proposta ou
sensível; (3) excluir ou cancelar; (4) falar por você fora do texto aprovado; (5) tornar público o
que é privado; (6) reescrever histórico — instrução de preenchimento, não texto instalado: na
instalação esta parentética inteira sai sempre, aprovada, corrigida ou rejeitada qualquer exceção;
fica só a lista final renumerada com a contagem dela, e exceção rejeitada/corrigida nunca sobrevive
aqui nem como exemplo).

Adicionais aprovadas: ‹EXCECOES_ADICIONAIS› ("nenhuma adicional" só com A2 aprovado e B18 aprovado
em branco (sem A2 ou B18 não aprovado: seção pendente nomeada, nunca essa frase),
escrito assim junto da lista em todos os arquivos governantes). Pastas
protegidas: ‹PASTAS_PROTEGIDAS› ("nenhuma declarada" só com os dois explícitos: A6 aprovado e B16
aprovado em branco (um só dos dois, ou qualquer um não aprovado: seção pendente nomeada, nunca essa
frase) (não aprovado: seção pendente nomeada), escrito
assim nos mesmos arquivos).

Fora das exceções, o desenho é: leitura é livre; rotina aprovada roda sozinha;
escrita externa relevante passa pelo portão de especificação e, quando a sua
regra pedir, pela sua aprovação do texto/lugar exatos. E um detalhe que evita
acidente: **aprovação sua não apaga trava combinada antes** (cadência de
publicação, limite de plataforma, horário de silêncio). Se a sua ordem colidir
com uma trava que você mesmo pôs, o agente sinaliza o conflito **antes** de
executar — a trava existe para proteger você do impulso do momento, inclusive
o seu.

**Limite honesto.** Autonomia é confiança acumulada, não interruptor: comece
estreita, alargue conforme o agente acerta com verificação, e estreite de
novo se ele errar no mesmo padrão. As exceções permanentes não são
desconfiança do agente — são a fronteira entre "ele executa por mim" e "ele
decide por mim", e essa fronteira é sua por desenho.

## 8. Script na frente do agente — regra fixa não precisa de julgamento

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

**Problema.** Conferência mecânica (contar itens, comparar número com a fonte,
ver se algo mudou) feita pelo agente custa token toda vez, varia com o humor
do contexto e — pior — pode "achar que está tudo bem" sem ter olhado. Ao
mesmo tempo, script que decide significado erra sem entender o que errou.

**Solução.** Divisão de trabalho por tipo de tarefa:

- **Regra fixa vira script:** coletar, contar, comparar, detectar mudança.
  Sem novidade, silêncio para a pessoa; custo: com o executor agendado `musimax-coleta-diaria`
  cumprindo os 4 critérios (dispara no horário sem acordar o agente, comando exato do script, código
  0 não acorda ninguém, código 2 entrega a saída integral ao agente) e conferido por teste
  registrado, sem novidade o agente nem acorda; sem isso, a rotina acorda o agente no horário
  aprovado, ele roda o script primeiro e encerra sem mensagem — custo mínimo de um despertar curto,
  nunca "zero tokens" absoluto. Canal padrão dos resumos: o chat da instalação, salvo correção no
  bloco. Decisão pelo
  código de saída (0 silêncio, 2 novidade/falha), nunca pelo texto.
- **Julgamento fica com o agente:** responder, decidir texto, avaliar
  contexto, triar lendo por completo.
- **Script nunca decide significado.** Novidade, divergência ou falha chegam
  ao agente **com o fato coletado** (pelo executor conferido, se houver; senão,
  na rodada do horário aprovado); quem interpreta é ele.
- **Falha de leitura é novidade.** Script que não conseguiu ler a fonte
  reporta a falha — nunca vira "tudo bem" por omissão. Silêncio só significa
  "conferi e não mudou", nunca "não consegui conferir".
- **URL pública é coletada de verdade:** o script baixa o corpo da página
  sem credencial e assina status, tamanho e hash; URL com credencial
  embutida ou host privado/local é rejeitada como FALHA código 2, sem
  baixar nada e sem imprimir a credencial, e configuração ou linha de
  base estruturalmente errada também é FALHA código 2 — nenhum outro
  código de saída; mudança externa (página
  editada, número trocado no HTML, página fora do ar) vira NOVIDADE/FALHA e
  chega ao agente no monitoramento diário — não fica invisível até alguém
  olhar. Arquivo local é assinado do mesmo jeito, por hash do conteúdo.
- **Superfície nova entra na coleta e no roteiro de coerência**
  (`~/workspace/musimax-estado/coerencia/ROTEIRO.md`) **no mesmo ciclo** em
  que é criada (seção 9): arquivo local dela em `"arquivos"` do
  `superficies.json` (cobertura exata do passo 4.6 em `"arquivos"`: governantes, índice, fichas,
  outbox, roteiro, metodo/, Detail Files, CONFIGs, script, config, superficies.json e arquivo local
  de superfície registrada), URL pública em `"urls"`, só-login só no roteiro — o que o script
  não observa e o roteiro não lista, ninguém monitora.
- **O agente audita os scripts** na revisão periódica: formato da fonte mudou,
  o script é corrigido — script desatualizado que cala é pior que nenhum
  script, porque fabrica confiança.

**Limite honesto.** Script é código que precisa de manutenção e pode quebrar
em silêncio se ninguém auditar; por isso a falha ser tratada como novidade e a
auditoria mensal (seção 9) fazem parte do mecanismo, não são extras. O script roda pelo comando
exato aprovado com destinos por parâmetro/config (--superficies, --base, --raiz-estado, --log,
--fuso ou --config com as cinco chaves superficies/base/raiz_estado/log/fuso; corrigir só o
superficies.json ou só o local de estado no B16 muda o parâmetro correspondente em
comando/agendamento/regras/docs e a propagação é testada executando o script no destino corrigido),
com log silencioso coleta-disparos.log na pasta de evidências aprovada (todo disparo grava
data/hora, código e saída, inclusive código 0); em conferência pendente, a rotina de despertar
musimax-monitoramento-diario roda 10 minutos depois só para ler o log e, achando a linha do disparo
agendado, registra a evidência de promoção, remove o agendamento de despertar e deixa
musimax-coleta-diaria como agendamento vigente único do diário (sem linha: continua pendente, roda o
script, reporta a falha do executor e mantém os dois nomeados com papéis distintos). Sem fuso
governante, a coleta continua executável com config fuso="não informado" e log sem deslocamento
rotulado tz=not-informed; só as rotinas agendadas ficam pendentes. A fronteira da coleta é
declarada, não disfarçada: o script só vê o corpo que o
servidor devolve sem login — comentário ou número atrás de login, ou conteúdo
montado por JavaScript no navegador, ele **não** coleta; essa superfície fica
no roteiro de coerência como não coletável automaticamente e é lida pelo
agente na auditoria mensal, declarada não lida quando não houver acesso.
Página muito dinâmica também pode gerar novidade frequente por mudança de
byte sem significado. Nem tudo que parece mecânico é: "a página pública
mudou" é script; "este comentário pede resposta?" é julgamento — e comentário
atrás de login, o script nem vê.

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

## 9. Auditoria e coerência periódica das superfícies públicas

**Problema.** Você publica em vários lugares — perfil, repositório, artigos,
redes. Cada superfície envelhece num ritmo: um número muda num lugar e fica
velho nos outros, um link quebra, um texto antigo passa a contradizer o atual.
Quem chega de fora vê a incoerência antes de ver a qualidade.

**Solução.** Dois ritmos complementares:

- **Monitoramento leve e frequente** (instalado: diário no horário
  aprovado — padrão 21h — no seu fuso, agendamento
  `musimax-monitoramento-diario`): o script coleta de verdade o que é
  coletável sem credencial — hash de arquivo local e status/tamanho/hash
  do corpo de cada URL pública registrada em `superficies.json` — e a
  mudança ou falha de leitura chega ao agente (executor conferido ou rodada
  do horário), no canal aprovado, e a rotina restabelece a linha de
  base depois do registro próprio, para mudança do próprio agente não
  virar novidade; é o agente que confere números e estado contra a fonte de
  verdade. Sem novidade e sem falha, silêncio para a pessoa (seções 5 e 8). Comentário/número atrás
  de login ou
  renderizado por JavaScript o script não coleta — limite declarado, não
  promessa escondida.
- **Auditoria profunda periódica** (instalada: mensal, no dia/horário
  aprovados — padrão dia 1º às 13h — no seu
  fuso, agendamento `musimax-auditoria-coerencia-mensal`): segue o roteiro
  em `~/workspace/musimax-estado/coerencia/ROTEIRO.md`, criado na instalação
  a partir das superfícies registradas — leitura letra por letra de cada
  uma (a só-login, com o acesso que houver; sem acesso, declarada não lida),
  coerência de números e termos contra a fonte de verdade, links, padrão de
  linguagem (fácil para quem chega, precisa para quem entende), exemplo
  preenchido onde promete exemplo, limites declarados onde promete
  resultado — **e a revisão dos scripts de coleta** (formato da fonte mudou,
  o script é corrigido e testado: mudança detectada, sem mudança silêncio,
  falha vira novidade). Registro na pasta de evidências (`auditorias/` com o mecanismo (f) aprovado;
  sem (f), `evidencias/`, sem promessa de auditoria).
  Amostragem, se houver, é **declarada** com método, tamanho e
  excluídos nomeados, veredito escopado ao lido — nunca declarar
  perfeito/coerente o que não foi lido, nem absoluto sobre o conjunto. Cobertura exata e fechada do
  monitoramento, a mesma do passo 4.6, do índice e do método: em "arquivos", os 4 governantes da
  raiz (absoluto), INDICE.md, cada ficha criada, outbox.md, coerencia/ROTEIRO.md, os 4 docs de
  metodo/, cada Detail File criado (absoluto), cada `automacoes/<slug>/CONFIG.md`,
  scripts/coleta_estado.py, scripts/coleta-config.json, o próprio superficies.json e o arquivo local
  de cada superfície registrada (item de mecanismo rejeitado/caído sai da lista); em "urls", só URL
  pública registrada, sem credencial/token e com host público; fora sempre: auditorias/,
  evidencias/, base, pendente, trava, log e backup (única exceção temporária: arquivo de teste do
  executor, só durante o teste, removido ao fim); login/JavaScript e agendamentos não são coletados
  pelo script — agendamento é conferido na mensal (e na rodada diária no modo despertar); superfície
  nunca registrada não é monitorada. Com fuso governante e sem suporte a agendamento, a instrução
  fica
  gravada em `rotina-monitoramento.md` e
  `coerencia/rotina-auditoria-mensal.md` e a pendência é declarada. Sem
  fuso governante, nenhum agendamento diário/mensal é criado e nenhuma
  instrução rotina-*.md é criada nessa instalação — nem se também faltar
  suporte a agendamento; ela só nasce com fuso governante e sem suporte
  a agendamento, a mesma verdade do passo 5 do prompt: config
  fuso="não informado", script/base/teste de silêncio executáveis e
  pendência de fuso declarada no índice e na ficha de instalação —
  nunca "de pé" sem evidência na lista de agendamentos, nunca UTC.

E a regra que impede o buraco nascer: **superfície nova entra no roteiro de
coerência e no monitoramento (`superficies.json`: arquivo local em
"arquivos", URL pública em "urls") no mesmo ciclo em que é criada**, sem
você precisar lembrar. Sem o mecanismo (h) aprovado, não há roteiro nem
revisão periódica de scripts: a superfície entra só na coleta e o script é
revisto quando der FALHA ou o formato da fonte mudar. Quem cria a página,
o perfil ou o artigo registra a entrada nos dois lugares antes de declarar
pronto.

Fora do ciclo, a auditoria não é desculpa para esperar: achou algo fora do
padrão em qualquer momento, corrige-se no mesmo ciclo dentro da autonomia —
erro parado pode ser visto justamente no pico de visibilidade. A auditoria
periódica é a rede de garantia, não o único momento de corrigir.

**Limite honesto.** Auditoria profunda custa tempo e tokens; por isso ela é
periódica e o monitoramento frequente é mecânico. Superfície que a ferramenta
não consegue ler (plataforma sem acesso, página que exige login manual) é
declarada como não lida, com divergência virando proposta para você — nunca
"coerente" por falta de leitura. E artigo antigo datado é registro histórico:
não se reescreve o passado para atualizar número; novidade entra em texto novo.

## 10. Sobrecarga de coordenação — corrigir e avisar

**Problema.** Quando as frentes passam do que a coordenação aguenta, os sinais
aparecem antes do erro: critério de pronto afrouxando, "passou" sem leitura de
volta, número copiado em vez de contado, frentes demais no mesmo recurso.
Continuar executando sobrecarregado é o que transforma atraso em erro
publicado.

**Solução.** Ao detectar os sinais, o agente aplica a escada de correção **sem
esperar você pedir**, um degrau de cada vez, subindo só se o anterior não
resolver — e **avisando você** do que detectou e do que fez (correção
silenciosa não cumpre a garantia):

1. **Externalizar o estado** — ordem, progresso e fonte de verdade em artefato
   legível (checklist, arquivo do projeto), nunca só "na cabeça" do coordenador;
2. **Limitar trabalho em andamento** — uma frente por vez no mesmo recurso,
   fechar uma antes de abrir outra;
3. **Congelar escopo novo** — ideia surgida no meio vai para a fila;
4. **Automatizar o mecânico** — conferência de regra fixa vira script (seção 8);
5. **Dividir a coordenação por subdomínio** — só se a sobrecarga persistir;
6. **Escalar para a sua decisão de prioridade**, com o estado da fila como
   evidência — não com uma pergunta vaga.

**Limite honesto.** A escada corrige coordenação, não capacidade: se o volume
simplesmente excede o tempo e o orçamento, o degrau 6 é o destino honesto, e
a decisão de prioridade é sua. E o primeiro sinal manda voltar ao degrau 1
antes de seguir — pular direto para "trabalhar mais rápido" é o sintoma, não a
cura.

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


## 11. O sistema em uma página

```text
SOUL (como pensar) ──┐
IDENTITY (quem é) ───┤
MEMORY (fatos) ──────┼─► agente que lembra, confere e para na hora certa
AGENTS (convenções) ─┘        │
                              ├─ portão de especificação antes de delegar/escrever fora
                              ├─ coordenador → executor → verificador independente
                              ├─ estado externo: número só da fonte, "não conferido" declarado
                              ├─ correção sua vira regra registrada (sistêmica)
                              ├─ token gasto onde importa; silêncio sem novidade
                              ├─ chat por assunto, roteio curto
                              ├─ autonomia ampla dentro das exceções aprovadas
                              ├─ script confere regra fixa; agente julga
                              ├─ ambiente primeiro; automação só depois do método
                              ├─ registro na ficha antes de declarar entrega pronta
                              ├─ auditor separado (quem faz não se audita); produto
                              │  interativo testado fisicamente, cobertura declarada
                              ├─ outbox: intenção com chave única e trava antes do efeito
                              │  externo, confirmação depois, INCERTO visível
                              └─ monitoramento diário (script coleta arquivo +
                                 URL pública) + auditoria mensal de coerência
                                 com roteiro de superfícies e revisão de scripts
```

Nenhum mecanismo isolado faz o trabalho: arquivo sem verificação vira
decoreba, delegação sem ficha vira aposta, autonomia sem exceção vira risco,
script sem auditoria vira confiança falsa. Rejeitar o auditor na calibração não apaga o resto em
silêncio: sem (f), vale o mapa completo de remoção do A1: sai a regra 13; regra 2 vira leitura de
volta do executor declarada autochecagem; regra 12 perde só "auditor" da lista de portões; regra 14
(e) fica inteira sem a frase final do auditor; regra 16 (b) fica inteira com trava 2 como
autochecagem e risco alto com aprovação expressa da pessoa do ato exato — (b)/(e) não quebram em
silêncio. O MusiMax é o conjunto — e cada
peça pode ser adotada, medida e, se não se pagar, simplificada ou aposentada
com o motivo registrado. Sistema bom é o que continua merecendo existir.

Onde cada mecanismo mora depois de instalado: os 4 arquivos na raiz
(`~/SOUL.md`, `~/IDENTITY.md`, `~/MEMORY.md`, `~/AGENTS.md` — com a regra
resumida completa do portão na regra 16 do AGENTS e o SOUL mandando
consultá-la), o estado em `~/workspace/musimax-estado/` (índice, método
completo com os 4 documentos em `metodo/` (método, portão, como funciona
junto e guia de instalação/primeira semana, placeholders preenchidos e
links íntegros), ficha por frente, outbox,
superfícies, roteiro de coerência em `coerencia/ROTEIRO.md`, script de
coleta, auditorias), Detail Files pela tabela fechada de Detail Files de slug fixo (trabalho B5,
formacao B6, objetivos B7 objetivo ou prazo, projetos B8, como-aprende B10 respondido, estudos B11,
financas B12, familia-saude-valores B13, equipamentos B14, conteudo-publico B15 qualquer subcampo
mesmo sem conta, automacoes B17; ponteiro na seção da MEMORY e linha na lista final só onde o
arquivo nasce; B1/B2/B3/B4/B9/B16/B18 não criam arquivo, por regra fechada), os dois
agendamentos no seu fuso e canal aprovado (diário e auditoria mensal nos
horários aprovados — padrão 21h e dia 1º às 13h, canal padrão chat da
instalação — conferidos na lista contra os valores aprovados; sem
suporte, pendência declarada; sem fuso governante, script executável e rotinas pendentes de fuso,
sem agendamento), a automação pedida com o registro do ramo da tabela fechada do destino da
automação (completo com ficha, `automacoes/<slug>/CONFIG.md`, agendamento
`musimax-automacao-<slug>`, superficies.json, roteiro, índice, memória só com (a), destino fixado e
(c); (iii) completo menos superficies com (a) aprovado e destino fixado, sem (c); reduzido
CONFIG+MEMORY sem A1, sem (a) ou sem destino fixado; nada sem A11)
e a linha de base final com teste de silêncio depois da última escrita
monitorada, incluída a automação — a mesma ordem canônica no prompt, no
guia e no método. Tudo criado e conferido na instalação de 2 comandos,
não só descrito.

O detalhamento operacional de cada portão — ambiente primeiro, estado externo,
script × agente, erro vira regra, registro antes da entrega, auditor separado
com teste físico, outbox e exceções permanentes, com exemplo fictício rotulado
preenchido regra por regra — está em
[`metodo-operacional.md`](metodo-operacional.md).
