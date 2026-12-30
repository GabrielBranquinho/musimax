# Instalação e primeira semana

> **Rótulo:** este é o guia da instalação **manual (alternativa)** e da
> primeira semana. O caminho principal é o prompt único do
> [README](../README.md) — colar, responder uma vez, pronto. Use este
> guia se preferir copiar arquivo por arquivo, ou para os testes da
> primeira semana depois de instalar por qualquer caminho.

> **Em uma frase:** você copia quatro arquivos-modelo para a sua conta do Muse,
> preenche os espaços marcados, aprova um bloco único de padrões — e na primeira
> semana testa, de propósito, as três coisas que fazem o sistema valer a pena:
> discordância fundamentada, delegação com ficha e correção que vira regra.

Tempo estimado de instalação: 30 a 60 minutos, a maior parte na conversa de
calibração. Não precisa saber programar. Se travar em algum passo, o erro mais
comum de cada etapa está listado na seção 6.

Antes de começar, vale ler [como-funciona-junto.md](como-funciona-junto.md)
para saber o que cada arquivo faz. Este guia é o passo a passo; aquele é o
porquê.

---

## 1. Pré-requisito

- **Uma conta Muse ativa**, com acesso aos arquivos do agente (`SOUL.md`,
  `IDENTITY.md`, `MEMORY.md`, `AGENTS.md`) e ao espaço de trabalho
  (`~/workspace/`). É nesses arquivos que o MusiMax mora: ele não é um
  programa separado, é o conteúdo e as regras dentro deles.
- **Os templates deste repositório** (pasta `templates/`), baixados ou abertos
  para copiar.
- **15 minutos de atenção** para a calibração. Não instale com pressa entre
  duas reuniões: a qualidade da MEMORY inicial decide quanto o agente vai
  acertar na primeira semana.

> **Segurança, antes de tudo:** nenhum template pede senha, token, chave ou
> dado bancário — e você nunca deve escrever credencial em arquivo de memória
> ou convenção. Se algum modelo que você encontrar por aí pedir isso, não é
> deste sistema. Senha mora no cofre de credenciais da plataforma, nunca em
> texto.

## 2. Copiar cada template para onde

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

1. **Faça backup do que já existe.** Se a sua conta já tem esses arquivos com
   conteúdo seu, copie os atuais para `~/workspace/backup-antes-do-musimax/`
   (com a data no nome da pasta). Instalação boa é reversível: se não gostar,
   você volta atrás em um minuto.
2. **Copie um template de cada vez** para o destino da tabela. Se já houver
   conteúdo seu no destino, preserve e mescle em vez de substituir
   apagando (backup do passo 1 antes; nada seu sai sem a sua aprovação). Não misture: não cole o SOUL dentro da MEMORY "para ficar tudo
   junto" — a separação é o mecanismo (veja
   [como-funciona-junto.md](como-funciona-junto.md), seção 1).
3. **Confira lendo de volta.** Abra cada arquivo no destino e confirme que o
   título e as seções são os do template certo. Trinta segundos aqui evitam a
   semana inteira de "o agente está estranho" por arquivo trocado.
4. **Não crie arquivos extras agora.** Skills, rotinas e automações entram
   depois que a base estiver calibrada — uma validação por vez (seção 7).

## 3. Preencher os placeholders: obrigatório × opcional

Os templates usam espaços marcados no formato `{{ASSIM}}`. Nem todos têm o
mesmo peso:

### Obrigatório (sem isso o sistema não funciona)

| Placeholder | Onde | Como preencher |
|---|---|---|
| `{{NOME_DO_USUARIO}}` e como quer ser chamado | MEMORY, IDENTITY | Nome e forma de tratamento. Sem isso o agente chuta — e chutar identidade é o primeiro erro que você vai corrigir. |
| fuso horário (sem placeholder próprio: registrar na MEMORY) | MEMORY | Ex.: `America/Sao_Paulo`. Toda rotina, prazo e "amanhã" depende disso. |
| `{{IDIOMA_PRINCIPAL}}` | MEMORY, IDENTITY | Idioma principal das respostas e o seu nível em outros idiomas que usa (sem inflar: o agente vai prometer em seu nome o que estiver escrito). |
| `{{NOME_DO_AGENTE}}` e tom | IDENTITY | Nome e caráter que você quer: direto, formal, bem-humorado. Tom não declarado vira tom padrão genérico. |
| `{{EXCECOES_PERMANENTES}}` | AGENTS | As do sistema, sempre decisão sua: **gastar qualquer valor**, **comercial/proposta/sensível**, **excluir/cancelar** e **falar por você** fora do texto aprovado (mais tornar público o que é privado e reescrever histórico). Acrescente as suas (ex.: "não responder e-mail de cliente sem eu aprovar o texto"). |
| `{{SITUACAO_ATUAL_COM_DATA}}` e `{{PENDENCIAS_VIGENTES_COM_DATA}}` | MEMORY | Suas frentes reais (2 a 5), uma linha cada, com estado atual e pendências. É o que permite ao agente priorizar e não misturar assuntos. |

### Opcional (melhora, mas pode vir depois)

- Preferências de formato (tabela × texto corrido, resposta curta × detalhada);
- Ferramentas que você usa e onde cada tipo de coisa mora (documentos,
  planilhas, tarefas);
- Horários de silêncio e rotina típica;
- Pessoas e grupos importantes, com uma linha de contexto cada;
- Metas de médio prazo e o que você está estudando/aprendendo.

Regra prática: **placeholder obrigatório vazio é defeito; opcional vazio é só
adiado.** Se não souber preencher um obrigatório, escreva explicitamente
"ainda não definido — perguntar antes de presumir". Lacuna declarada é
informação; lacuna silenciosa vira invenção do agente.

E um cuidado de escrita: fato que muda leva **data**. "Trabalho no projeto X
(desde mar/2026)" envelhece bem; "trabalho no projeto X" vira mentira sem
avisar quando o projeto acabar.

## 4. Calibração: bloco único de padrões, mínimo de perguntas

**Ambiente primeiro, automação depois.** A sequência de instalação é:
princípios → identidade → memória → convenções com o método operacional
completo ([`metodo-operacional.md`](metodo-operacional.md): estado externo,
portão de especificação, script na frente do agente, erro vira regra, registro
antes da entrega, auditor separado com teste físico, outbox, exceções) →
estado externo de cada frente → **só então** qualquer automação ou rotina.
Automação sobre ambiente sem método só automatiza o erro.

E calibrar não é interrogatório. O agente apresenta **um bloco único** com
todos os padrões que vai adotar; você corrige só o que não aceita. Silêncio no
resto = padrão aceito. Cole esta abertura (adapte o que quiser):

```text
Instalei os arquivos do MusiMax (SOUL, IDENTITY, MEMORY, AGENTS) e o
método operacional. Calibre comigo em 2 blocos de pergunta, não mais:
1. Apresente UM bloco único com todos os padrões que você vai adotar
   (método completo + exceções permanentes: gastar, comercial/sensível,
   excluir/cancelar e falar por mim são sempre decisão minha) e me
   pergunte só: o que eu não aceito ou quero mudar nesse bloco?
2. No mesmo bloco, peça só os dados que nenhum padrão inventa: quem sou
   eu e como devo ser tratado, o que faço e busco, meus projetos atuais
   e meu fuso horário (ex.: America/Sao_Paulo). Se já houver conteúdo
   meu nos arquivos, o bloco traz o plano de fusão (backup datado,
   preservar e mesclar) e meu "aprovado" já aprova esse plano, sem
   comando extra.
Escreva nos arquivos só o que eu responder, registre cada resposta para
nunca reperguntar e, no fim, leia de volta o resumo do que entendeu,
apontando contradição ou lacuna que perceber.
```

O que esperar — e o que cobrar:

- **Automação junto, onboarding um só.** Se você colar o prompt de uma automação (ex.: vagas, com currículo anexado) na mesma mensagem da instalação, o agente funde padrões do ambiente, padrões/pacote da automação e dados que faltarem numa mensagem só, e a sua resposta única ("aprovado" + correções + dados) fecha os dois: 2 comandos seus no total. Dois onboardings em sequência é defeito.
- **Dois blocos, não vinte perguntas.** Se o agente perguntar regra por regra
  ou confirmar o que já estava no bloco, corrija na hora: confirmação demais
  é defeito, e essa já é a primeira correção virando regra (seção 5, teste 3).
- **Ele escreve só o que você disse.** Se ele "completar" um fato que você não
  deu, aponte: fato inventado na MEMORY contamina tudo depois.
- **A leitura de volta no fim é obrigatória.** É a sua chance de ver o que ele
  entendeu — que nem sempre é o que você disse. Contradição apontada por ele
  nessa hora é o sistema funcionando, não defeito.
- **Feche com as exceções em voz alta.** Peça: "repita minhas exceções
  permanentes". Se ele errar uma, corrija e peça para registrar no AGENTS.md
  na hora.

Guarde a transcrição ou um resumo dessa conversa no seu espaço de trabalho:
daqui a um mês, ela é a evidência do que foi combinado — e do que mudou.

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
vaga de propósito. Exemplo fictício: "organiza a página de horários da loja e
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
| **Template no arquivo errado** | Agente mistura personalidade com fato, ou ignora princípios. | Conferir a tabela da seção 2 lendo cada arquivo de volta; trocar o conteúdo, não o nome do arquivo. |
| **Placeholder obrigatório vazio** | Agente presume nome, fuso ou exceção — e erra em público. | Preencher ou declarar "não definido — perguntar antes de presumir" (seção 3). |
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
4. **Superfície nova entra no monitoramento no mesmo ciclo.** Criou página,
   perfil ou publicação nova? Ela entra na lista de coerência e na coleta de
   estado na hora — não "quando der". O que ninguém observa envelhece em
   silêncio.
5. **Revisão periódica enxuga e confere.** Uma vez por mês (ou no seu ritmo),
   leia os quatro arquivos letra por letra: fato velho sai ou ganha data,
   regra duplicada vira uma só, contradição é resolvida decidindo qual vale.
   Amostragem declarada é aceitável; declarar "tudo conferido" sem ter lido,
   não.
6. **Correção continua virando regra.** A evolução do sistema é, na maior
   parte, o acúmulo das suas correções bem registradas. Se você parou de
   corrigir, ou o sistema ficou bom, ou você parou de olhar — a revisão
   periódica distingue os dois casos.

## 8. Resumo da primeira semana

```text
Dia 0   backup → copiar 4 templates → preencher obrigatórios → calibração
Dia 1–2 teste 1: discordância fundamentada
Dia 3–4 teste 2: delegação com ficha e conferência item a item
Dia 5–7 teste 3: correção que vira regra registrada e aplicada sozinha
Fim     critério da seção 5 com evidência; ajuste de regra, não automação nova
```

Se a semana fechar bem, o próximo passo natural é escolher **uma** automação
ou rotina para validar — com ficha, critério de parada e medição — usando o
portão de [agente-de-especificacao.md](agente-de-especificacao.md). O sistema
cresce por acerto verificado, não por acúmulo de peças.
