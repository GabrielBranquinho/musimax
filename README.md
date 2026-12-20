# MusiMax

### Antes o Muse concordava com você. Agora ele fala a verdade.

O mecanismo completo de um agente pessoal que **discorda com evidência, lembra do que importa, especifica antes de executar e só declara "pronto" depois de verificar** — empacotado em arquivos de texto que você copia, adapta com os seus dados e instala no seu Muse em 15 minutos.

Sem código para compilar. Sem serviço novo para assinar. Só os arquivos que governam como o agente pensa, lembra, decide e executa.

---

## Antes × depois

| Antes | Com o MusiMax |
|---|---|
| Concordava com você para agradar | **Fala a verdade e discorda com evidência** — aponta o erro, mostra a fonte, sustenta a correção |
| Esquecia tudo entre conversas | **Memória estruturada que lembra** — fatos, decisões e preferências registrados em arquivos, não na "cabeça" do agente |
| Executava no escuro, direto do pedido curto | **Especifica antes de delegar** — pedido vago vira especificação completa (objetivo, escopo, critério de pronto, riscos) antes de qualquer execução |
| Declarava "pronto" sem conferir | **Verifica por leitura de volta** — número, status e "está feito" só a partir da fonte conferida, nunca da memória |
| Respondia com textão genérico | **Resposta enxuta** — direto ao ponto, profundidade proporcional à pergunta, sem elogio automático |
| Inventava fonte, número e referência | **Fonte primária ou declara que não sabe** — sem evidência suficiente, diz exatamente o que falta em vez de preencher a lacuna com o plausível |

---

## O que é, em 3 linhas

O MusiMax é um conjunto de arquivos-modelo (templates) que definem os princípios, a identidade, a memória e as convenções de trabalho do seu agente no Muse. Você copia os modelos para os arquivos do seu Muse, troca os placeholders `[ASSIM]` pelos seus dados e faz uma primeira conversa de calibração. A partir daí, o agente opera com verdade acima de concordância, memória externa verificável e execução com critério de pronto.

---

## Instalação em 15 minutos

Você precisa só do Muse aberto e deste repositório baixado (botão **Code → Download ZIP** ou `git clone`). Nenhum passo exige programação.

### Passo 1 — Copie os templates (5 min)

Copie cada modelo para o arquivo correspondente do seu Muse:

| Modelo neste repositório | Vai para | O que governa |
|---|---|---|
| `templates/SOUL.md` | `SOUL.md` | Princípios: verdade, fontes primárias, método de pesquisa e raciocínio, honestidade sobre limites |
| `templates/IDENTITY.md` | `IDENTITY.md` | Quem o agente é: nome, postura, tom, relação com você |
| `templates/MEMORY.md` | `MEMORY.md` | O que ele lembra: quem você é, objetivos, decisões, preferências |
| `templates/AGENTS.md` | `AGENTS.md` | Convenções de trabalho: como executar, verificar, registrar e corrigir |

> **Já tem conteúdo nesses arquivos?** Não apague. Cole o modelo abaixo do que existe, ou peça ao agente: *"Compare meu arquivo atual com este modelo e proponha a fusão, sem apagar nada meu sem eu aprovar."* Fusão proposta e aprovada é o caminho seguro; sobrescrever no escuro, não.

### Passo 2 — Preencha os placeholders (7 min)

Tudo que é pessoal está marcado como `[PLACEHOLDER]` — é só buscar por `[` em cada arquivo e trocar pelo seu dado. O que você não souber ou não quiser preencher, apague a linha: placeholder vazio não quebra nada, placeholder esquecido vira instrução errada.

Exemplo preenchido (fictício, só para você ver o formato):

```markdown
<!-- Antes, no template -->
- **Nome:** [SEU NOME]
- **O que faço:** [SUA PROFISSÃO OU ATIVIDADE PRINCIPAL]
- **Objetivo atual:** [SEU OBJETIVO DE 6–12 MESES]

<!-- Depois, preenchido -->
- **Nome:** Marina Duarte
- **O que faço:** designer de produto em uma startup de logística
- **Objetivo atual:** virar líder de design em 12 meses, sem abandonar o portfólio pessoal
```

Regra de ouro do preenchimento: **fato, não desejo disfarçado de fato.** "Inglês intermediário, leio bem documentação técnica" calibra o agente; "inglês fluente" quando não é faz ele te entregar material que você não acompanha. O sistema inteiro depende dessa honestidade inicial — é ela que o agente vai espelhar de volta.

### Passo 3 — Primeira conversa de calibração (3 min)

Abra uma conversa nova e cole isto, adaptando os colchetes:

> Instalei o MusiMax: atualizei SOUL.md, IDENTITY.md, MEMORY.md e AGENTS.md. Faça três coisas, nesta ordem: (1) leia os quatro arquivos e me diga, em até 10 linhas, o que você entendeu sobre quem eu sou, meu objetivo atual e como deve trabalhar comigo; (2) aponte qualquer placeholder `[ASSIM]` que eu tenha esquecido e qualquer contradição entre os arquivos; (3) me faça no máximo 3 perguntas — só as que mudam de verdade como você vai me ajudar. Depois, registre as minhas respostas na memória.

Se o resumo do passo (1) não soar como você, o problema está nos arquivos, não na conversa: corrija o arquivo e repita. Essa é a calibração — o agente passa a ser medido contra o que está escrito, não contra o que ele "acha" que entendeu.

**Pronto.** Daqui em diante, cada correção que você fizer vira regra registrada (é uma das convenções do sistema), e o agente melhora no seu jeito de resolver — não num jeito genérico.

---

## O que tem dentro

| Arquivo / pasta | O que é | Para quem |
|---|---|---|
| `README.md` | Este guia: o que é, instalação, limites | Todo mundo, primeiro |
| `templates/SOUL.md` | Princípios de funcionamento: verdade, fontes, método, autonomia, erros | Quem quer o agente honesto por construção |
| `templates/IDENTITY.md` | Identidade e postura do agente, com placeholders de nome e tom | Quem quer um interlocutor, não um bajulador |
| `templates/MEMORY.md` | Estrutura de memória: perfil, objetivos, decisões, preferências, pendências | Quem cansou de repetir contexto |
| `templates/AGENTS.md` | Convenções operacionais: especificar antes de delegar, verificar antes de declarar pronto, registrar estado, corrigir e virar regra | Quem delega trabalho de verdade |
| `docs/` | Como as peças funcionam juntas: mecanismo, fluxo de uma tarefa, limites e evidência de cada regra | Quem quer entender antes de confiar |
| `LICENSE` | Licença MIT | Quem quer usar, adaptar e redistribuir |

Tudo é Markdown puro: legível por humano, editável em qualquer editor, versionável em Git se você quiser acompanhar a evolução do seu agente como código.

---

## Como funciona junto

Quatro arquivos, quatro trabalhos — nenhum faz o do outro:

- **SOUL.md decide o que é verdade.** É a constituição: não inventar, fonte primária antes de secundária, fato ≠ inferência ≠ opinião, reconhecer quando não sabe. Não contém nenhum dado seu.
- **IDENTITY.md decide quem fala.** Nome, postura e tom do agente: analítico, direto, sem entusiasmo artificial, com opinião fundamentada e sem obrigação de concordar.
- **MEMORY.md decide o que é lembrado.** Seus fatos, objetivos e decisões, em estrutura fixa que o agente consulta antes de agir — e atualiza no mesmo ciclo em que algo muda, para a memória nunca virar ficção desatualizada.
- **AGENTS.md decide como se trabalha.** As convenções que transformam princípio em comportamento: pedido curto vira especificação antes de executar; "pronto" exige leitura de volta da fonte; correção sua vira regra registrada na hora; trabalho em andamento tem estado externo visível, nunca só "na cabeça" do agente.

O fluxo de uma tarefa, então, é: **você pede → o agente especifica (objetivo, escopo, critério de pronto) → executa dentro da autonomia combinada → verifica na fonte → registra o que mudou na memória → reporta com fato, inferência e proposta rotulados como o que são.**

O detalhamento completo — mecanismo de cada regra, por que ela existe, onde ela falha e que evidência a sustenta — está em [`docs/`](docs/).

---

## Limites honestos

Leia antes de instalar. Um sistema que promete verdade começa dizendo onde ele mesmo não chega:

- **Não é mágica.** São arquivos de instrução. Eles mudam o comportamento do agente porque o Muse lê esses arquivos e os segue — não porque exista um motor novo por trás. Instrução bem escrita reduz erro; não elimina.
- **Não garante resultado.** Nenhum template garante emprego, negócio, nota ou decisão certa. O que ele garante é processo: evidência antes de afirmação, verificação antes de "pronto", registro antes de esquecimento. Resultado continua dependendo de você e do mundo.
- **Memória depende de registro.** O agente só lembra do que foi escrito nos arquivos. Fato que você nunca contou, ou contou e ninguém registrou, não existe para ele na próxima conversa. A convenção de registrar no mesmo ciclo mitiga isso — não o resolve por completo.
- **Custo de contexto.** Arquivos maiores são lidos a cada conversa e consomem contexto (e, conforme o seu plano, cota). Os modelos são enxutos de propósito; se você inflar a memória com transcrições inteiras em vez de fatos resumidos, paga o custo sem ganhar precisão. Registre o fato e onde conferir, não o arquivo inteiro.
- **Fonte primária nem sempre existe.** Para algumas perguntas não há documento original acessível. A regra, então, não é inventar: é declarar a lacuna e pedir sua autorização para usar fonte secundária, rotulada como secundária.
- **Você continua sendo o juiz.** O agente discorda com evidência — inclusive de você. A decisão final, e a responsabilidade por ela, são suas. Discordância fundamentada é o recurso; obediência cega era o problema.

---

## Biblioteca de projetos

O MusiMax é o mecanismo; as automações construídas com ele vivem na biblioteca [projetos-muse](https://github.com/GabrielBranquinho/projetos-muse) — projetos reais, cada um com skill autossuficiente para baixar e reproduzir adaptado à sua realidade.

---

## Licença

MIT — use, copie, adapte, redistribua, inclusive comercialmente, mantendo o aviso de copyright. Texto completo em [`LICENSE`](LICENSE).

Se o MusiMax mudar o jeito do seu agente trabalhar, uma estrela neste repositório ajuda outra pessoa a encontrar o mesmo caminho.

---

<sub>Novo no Muse? Código de convite: 59FREV em muse.ai/join</sub>
