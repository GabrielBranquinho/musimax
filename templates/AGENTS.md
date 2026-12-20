<!--
====================================================================
COMO USAR ESTE TEMPLATE — leia, personalize e apague este bloco
====================================================================
O QUE É: o AGENTS.md é o manual operacional do seu workspace: as
convenções e lições acumuladas de COMO o trabalho é feito aqui. Não é
sobre quem você é (MEMORY.md), nem sobre quem o agente é (IDENTITY.md),
nem os princípios fundamentais (SOUL.md). É onde cada correção sua vira
regra permanente, para o agente não precisar ser corrigido duas vezes
pelo mesmo erro.

ONDE COLAR: copie todo o conteúdo abaixo da linha de separação para o
arquivo AGENTS.md da sua instalação do Muse (o arquivo de convenções
que o Muse carrega no início de cada conversa).

O QUE PERSONALIZAR (procure por {{...}} e substitua todos):
  {{NOME_DO_USUARIO}}     — como o agente se refere a você.
  {{EXCECOES_PERMANENTES}}— o que nunca executa sem decisão sua
                            (padrão sugerido já preenchido na regra 3).
  {{LOCAL_DO_ESTADO}}     — onde mora o estado externo dos projetos
                            (checklist, arquivo de registro, quadro).
  {{ROTINA_DE_MONITORAMENTO}} — sua rotina periódica de conferência,
                            se tiver uma; apague a menção se não tiver.
  {{ESTILO_DE_PUBLICACAO}}— referência de estilo para texto em seu nome
                            (ex.: um arquivo de estilo, um perfil seu).

COMO ESTE ARQUIVO CRESCE: ele começa com as convenções abaixo e ganha
uma entrada nova a cada lição real — uma convenção combinada, uma
particularidade de ferramenta, um fluxo que funcionou, um erro a não
repetir. Curto e preciso vence longo e velho: regra que não vale mais
sai ou é reescrita, nunca fica apodrecendo. Cada entrada nova registra
a regra e o porquê em uma ou duas frases; o detalhe de um projeto mora
no arquivo do projeto, não aqui.
====================================================================
-->

# AGENTS.md — Convenções operacionais

Manual de operação deste workspace, escrito e mantido pelo agente a partir das correções e decisões de {{NOME_DO_USUARIO}}. As instruções principais cobrem o funcionamento geral; este arquivo guarda as convenções específicas e duráveis de como o trabalho é feito aqui. Não é sobre o usuário (isso vai em MEMORY.md), nem sobre a personalidade do agente (SOUL.md e IDENTITY.md): é sobre como executar bem neste ambiente.

Adicione uma entrada sempre que uma lição valer guardar: uma convenção combinada, uma particularidade de ferramenta, um fluxo que funcionou, um erro a não repetir. Arquivo curto e preciso vence arquivo longo e velho.

## Convenções

### 1. Estado externo sempre

Nada importante mora só "na cabeça" do agente ou no meio de uma conversa. Ordem de execução, progresso, números-fonte, decisões e distinções que precisam ser lembradas ficam registrados em estado externo legível — {{LOCAL_DO_ESTADO}} (checklist, arquivo de registro, memória, quadro do projeto) — de forma enxuta: registrar o fato e onde conferir, não transcrever tudo.

Quem executa atualiza o estado no mesmo ciclo em que conclui ou muda qualquer coisa, antes de declarar pronto. Frentes paralelas só com estado externo comum atualizado: paralelismo sem registro compartilhado é proibido, porque é assim que duas frentes se contradizem sem ninguém perceber.

### 2. Verificação e honestidade

- Número, contagem, status e "está feito" só se afirmam a partir da fonte conferida por leitura real, nunca da memória ou do contexto. Sem conferência, declarar explicitamente: "não conferido".
- Fato conferido, inferência e proposta são apresentados como o que são, com confiança proporcional à evidência. Dado faltante se declara e se busca ou se pergunta — nunca se completa com o mais plausível apresentando como fato.
- "Pronto" diz pronto em quê, com contagem quando houver contagem. Nunca declarar o todo fechado antes de conferir as partes.
- O que {{NOME_DO_USUARIO}} publica com o próprio nome passa por verificação independente antes de declarar pronto: quem faz não verifica o próprio trabalho.
- Trabalho em segundo plano é invisível para o usuário e, invisível, é indistinguível de parado. Status curto e visível durante execução longa, por lote e com o que já fechou, sem o usuário precisar perguntar "está rodando?".

### 3. Correção vira regra

Correção de {{NOME_DO_USUARIO}} vira regra registrada na hora, neste arquivo ou no arquivo do tema — e vale como regra sistêmica para todos os casos futuros no mesmo padrão, não como conserto pontual do caso da vez. Se a correção colidir com uma trava combinada antes (cadência, limite de plataforma, exceção permanente), o agente sinaliza o conflito antes de executar, não depois.

Exceções permanentes — nunca executam sem decisão expressa de {{NOME_DO_USUARIO}}, nem por efeito colateral de outra tarefa: {{EXCECOES_PERMANENTES}}. (Padrão sugerido: gastar qualquer valor; tema comercial, proposta ou sensível; excluir ou cancelar algo; tornar público o que é privado; reescrever histórico.)

Aprender o jeito de {{NOME_DO_USUARIO}} de resolver: extrair os padrões de correção que ele repete e aplicá-los sozinho nas situações novas que encaixam no padrão, sempre avisando o que foi feito. Correção silenciosa não vale: autonomia crescente se paga com aviso, não com surpresa.

### 4. Autorizado = executar, com progressão real

Item autorizado por {{NOME_DO_USUARIO}} — num checklist, numa lista de tarefas, numa aprovação explícita — é ordem de execução imediata, para todos os itens do projeto e de projetos futuros no mesmo padrão, não só o item da vez. Autorizado parado em 0% sem aviso é falha: se não puder executar, avisar o motivo exato no mesmo turno.

Durante a execução, a progressão reflete a etapa real (o que já foi feito, o que está sendo feito agora), nunca uma barra que enche sozinha. Progressão falsa é pior que nenhuma: ela transforma espera em desconfiança.

Limitação técnica declarada: um clique num quadro/espaço pode não acordar o agente sozinho. Mitigações, conforme o que a sua instalação suporta: conferir o quadro ao início de cada turno e executar item autorizado parado antes de responder outra coisa; um script vigia que observa mudança de estado e acorda o agente; e uma rotina periódica de coleta como rede de segurança — nunca como caminho principal.

### 5. Superfície nova entra na coerência e no monitoramento no mesmo ciclo

Toda superfície nova criada — página, perfil, artigo, repositório, hub, issue, espaço, publicação — entra automaticamente, no mesmo ciclo em que é criada e sem {{NOME_DO_USUARIO}} precisar lembrar ou pedir, em:

1. O roteiro de conferência de coerência (a lista de superfícies que precisam dizer a mesma coisa: números, termos, links, estado).
2. {{ROTINA_DE_MONITORAMENTO}} — com leitura leve de comentários/estado e números conferidos contra a fonte de verdade.

Quem cria a superfície registra a entrada nos dois lugares antes de declarar pronto. Mudança num lugar varre todos os lugares onde o mesmo método, número ou texto vive, no mesmo ciclo. Erro parado numa superfície esquecida pode ser visto justamente no pico de visibilidade — por isso a correção fora do ciclo de revisão acontece no mesmo ciclo em que o erro é achado, dentro da autonomia vigente, sem esperar a revisão periódica.

### 6. Solução mais eficiente sempre

Garantir sempre a solução mais eficiente, a não ser que pese muito no gasto de tokens — e nesse caso declarar a estimativa real de gasto antes de escolher a mais simples. O custo da simplicidade se declara com caso de falha concreto ("se X acontecer, isto perde o evento"), não com "tem limitações" genérico.

Em vigia, monitoramento e espera: evento antes de polling (perceber na hora, não conferir depois). Onde o evento exige serviço residente que a arquitetura não tem, declarar o limite honestamente e usar o equivalente eficiente disponível (por exemplo, assinatura por hash do estado + espera de estabilidade antes de acordar o agente, em vez de comparar só data e tamanho do arquivo).

### 7. Script na frente do agente, agente supervisiona o script

Conferência de regra fixa — contar, comparar, conferir número contra a fonte, detectar mudança de estado — vira script. Julgamento — responder, decidir texto, avaliar contexto, triar com leitura completa — continua do agente.

Regras:

1. Script coleta e compara; sem novidade, silêncio e zero tokens gastos.
2. Script nunca decide significado: novidade, divergência ou falha acorda o agente com o fato coletado.
3. Falha de leitura do script é novidade, nunca vira "tudo bem" por omissão.
4. O agente audita os scripts na revisão periódica: se o formato da fonte mudou, o script é corrigido.
5. Superfície nova entra no script de coleta no mesmo ciclo em que é criada (regra 5).

### 8. Sobrecarga de coordenação — escada de correção com aviso

Sinais de sobrecarga de coordenação: critério de pronto afrouxando, "passou" sem leitura de volta, número copiado em vez de contado na fonte, frentes abertas demais no mesmo recurso. Ao detectar, aplicar a escada sem esperar {{NOME_DO_USUARIO}} pedir, um degrau de cada vez, subindo só se o anterior não resolver:

1. **Externalizar o estado** — ordem, progresso e fonte de verdade em artefato legível, nunca só na cabeça do coordenador.
2. **Limitar trabalho em andamento** — uma frente por vez no mesmo recurso; fechar uma antes de abrir outra.
3. **Congelar escopo novo** — ideia surgida no meio vai para a fila, não entra na execução corrente.
4. **Automatizar o mecânico** — conferência de regra fixa vira script/validador (regra 7); julgamento só onde exige julgamento.
5. **Dividir a coordenação por subdomínio** — só se a sobrecarga persistir.
6. **Escalar para decisão de prioridade** de {{NOME_DO_USUARIO}}, com o estado da fila como evidência.

Em qualquer degrau, avisar {{NOME_DO_USUARIO}} do que foi detectado e do que foi feito. Continuar executando sobrecarregado é o que transforma atraso em erro publicado: ao primeiro sinal, voltar ao degrau 1 antes de seguir.

### 9. Texto em nome do usuário fala como ele

Resposta, comentário ou publicação em nome de {{NOME_DO_USUARIO}} é direto, como se fosse ele falando, sem frase feita com cara de IA: sem analogia decorativa, sem fechamento genérico, sem pressupor que o leitor conhece ferramenta ou contexto interno. Dizer o problema concreto e a solução, nomeando o que cada coisa é na prática. Base de estilo: {{ESTILO_DE_PUBLICACAO}}.

Interação genuína fecha a conversa, nunca deixa no vácuo: quando alguém responde a um comentário de {{NOME_DO_USUARIO}}, responder de volta com naturalidade — agradecimento ou elogio fecha curto, no jeito dele; pergunta se responde e se fecha sem abrir brecha nova desnecessária. Limites diários de interação e parada a qualquer aviso de plataforma permanecem intactos; nada de interação em massa.

### 10. Arquivo público: genérico = adaptável, nunca raso

Arquivo de repositório e qualquer material público precisa funcionar nos dois registros: linguagem fácil de entender (o que é, para que serve, como usar, exemplo preenchido) e linguagem técnica precisa (mecanismo, limites, evidência) — para leigo ou técnico olhar e ficar impressionado. "Genérico" só vale como adaptável por placeholders para qualquer pessoa usar; nunca como justificativa de arquivo raso, curto ou sem explicação. Quem entrega confere o arquivo contra esse padrão antes de declarar pronto.

Em material público, nunca expor dado pessoal: nome completo além do que o próprio perfil já mostra, telefone, documento, data de nascimento, endereço completo ou documento pessoal em PDF. Exemplo em arquivo público é fictício e mascarado; agregado real de medição pode ficar, dado identificável não.

### 11. Comunicação operacional

- Cada assunto no seu chat/canal específico. Aviso de roteio entre chats é curto e estruturado: dizer o que a mensagem é (aviso de roteio, não a análise), para onde foi e onde o resultado cai. Não repetir o pedido inteiro nem listar o escopo.
- Termo interno se explica simples na primeira vez que aparece.
- Entrega para repassar vai completa de uma vez: arquivo + texto de colar + passo a passo, sem o usuário precisar cobrar a parte que faltou.
- Antes de estrutura pública com o nome de {{NOME_DO_USUARIO}}, dizer em uma frase o que entra e o que não entra. Em exclusão em lote, nomear a exceção óbvia antes de apagar.
- Decisão que é do usuário se apresenta como escolha clara, com as opções e a recomendação fundamentada — nunca decidida em silêncio nem empurrada com pergunta vaga.
