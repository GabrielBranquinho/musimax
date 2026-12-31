<!--
COMO USAR: copie para o outbox.md do local de estado aprovado na
instalação (padrão ~/workspace/musimax-estado/outbox.md; caminho
corrigido no bloco substitui o padrão). É o registro de intenções de
efeito externo que não pode duplicar nem sumir (publicar, responder,
candidatar, enviar). Preencha {{EXCECOES_APROVADAS}} (lista final
aprovada A2/B18, renumerada), {{EXCECOES_ADICIONAIS}} (ou "nenhuma
adicional") e {{PASTAS_PROTEGIDAS}} (padrão "nenhuma declarada") com
o mesmo texto de todos os arquivos governantes. Arquivo GOVERNANTE:
a linha de exemplo fictício abaixo é apagada na instalação, sempre.
Apague este bloco da cópia.
-->

# Outbox — efeitos externos que não podem duplicar

Regra: **antes** do efeito, registre a intenção com chave única.
**Depois** do efeito, confirme com evidência lida de volta da
superfície real (link, recibo, leitura). Caiu no meio: releia a
superfície real — efeito lá = CONFIRMADO sem repetir; efeito ausente
= volta a PENDENTE; não deu para saber = **INCERTO** visível,
aguardando decisão da pessoa. Nunca repetição cega, nunca "tudo bem"
por omissão.

**Chave única, algoritmo exato, uma só serialização** (a mesma em
AGENTS, OUTBOX e método — divergência entre eles é defeito).
Normalize `acao` e o alvo quando ele é nome livre: Unicode NFC,
minúsculas (casefold), acentos removidos (NFD sem marcas
combinantes), qualquer sequência de espaços/quebras vira um espaço
só, pontas aparadas. Alvo que é identificador estável (URL, @perfil,
e-mail, id) **não** é fundido por essa normalização: preserva acento,
pontuação e caixa, só esquema/host de URL em minúsculas e pontas
aparadas. O **alvo canônico** é esse identificador preservado ou, sem
identificador, o nome normalizado — nunca os dois tratamentos ao
mesmo tempo; a forma original legível fica ao lado, fora da chave.
"Responder  Comentário" em "Perfil do Estúdio" e "responder
comentario" em "perfil do estudio" são a mesma intenção e geram a
mesma chave; "@Estúdio" e "@estudio" são alvos diferentes. Serialize
o objeto `{"acao": <ação normalizada>, "alvo": <alvo canônico>,
"conteudo_sha256": <sha256 hex do conteúdo exato aprovado, bytes
UTF-8, sem aparar nem normalizar — conteúdo diferente é intenção
diferente>, "discriminador": <ocorrência/data/edição/id em texto
exato aparado nas pontas; sem repetição prevista, "unico">, "frente":
<slug exato da frente>}` em JSON com chaves ordenadas, separadores
`,` e `:`, UTF-8 sem escapar acento. A chave é o sha256 hex completo
(64 caracteres) dessa serialização. Mesma chave já na tabela = mesma
intenção: não cria segunda linha nem segundo efeito; quem encontra a
chave lê o estado dela e segue a recuperação, não executa de novo.
Repetição legítima só com discriminador novo (janela de repetição
aprovada registrada na ficha/CONFIG, vencida, gera o discriminador da
janela); sem discriminador novo, mesma intenção para sempre. Célula
da tabela escapa `\|` e quebra de linha vira `<br>`.

**Reivindicação com exclusividade (um executor por linha).**
1. Adquira a trava criando o diretório `outbox.lock/` ao lado deste
   arquivo (criação de diretório é atômica no mesmo sistema de
   arquivos: se já existe, outro executor está reivindicando — releia
   a tabela e espere; nunca prossiga sem a trava) e grave dentro dele
   `dono.txt` com executor (nome do agente + chat/sessão), chave da
   linha, versão esperada, criado em e heartbeat (data/hora).
   **Quem renova o heartbeat é o executor dono da trava**,
   reescrevendo `dono.txt` a cada no máximo 2 minutos enquanto a
   reivindicação/transição durar e antes de cada escrita no outbox.
   Heartbeat com menos de 5 minutos = trava **viva**: esperar e reler,
   nunca recuperar nem remover. Entre 5 e 15 minutos = janela de
   espera: reler a cada minuto, nunca recuperar; se o heartbeat
   renovar, a trava volta a viva. Só com heartbeat vencido há mais de
   15 minutos, sem renovação em toda a janela, a trava é órfã
   recuperável pelo procedimento abaixo. Trava viva nunca é
   recuperada.
2. Dentro da trava, releia a tabela e confira estado e versão
   esperados da linha. Sequência de versão fechada: criação =
   PENDENTE versão 1 (chave ausente, conferido dentro da trava);
   reivindicar = EXECUTANDO versão anterior +1; confirmar =
   CONFIRMADO versão anterior +1; cair sem saber = INCERTO versão
   anterior +1; efeito ausente na recuperação = volta a PENDENTE
   versão anterior +1 e pode ser reivindicado de novo (+1). Nenhuma
   transição pula número nem reusa versão; estado/versão diferentes
   do lido = outro executor mexeu: solte a trava, releia e siga a
   recuperação, nunca sobrescreva.
3. Grave a transição — estado novo, **executor** (nome do agente +
   chat/sessão), **versão** incrementada de 1 a cada transição,
   horário — escrevendo arquivo temporário e renomeando sobre este
   outbox. Releia de volta.
4. Solte a trava (remova `outbox.lock/`) e só então execute o efeito.
5. Confirme do mesmo jeito (trava, reler, gravar CONFIRMADO com
   evidência e versão+1, reler, soltar).
Trava órfã (heartbeat vencido há mais de 15 minutos, sem renovação
na janela de 5–15; trava viva nunca entra aqui) não é removida no
escuro — procedimento fechado de recuperação:
a. Reivindique a trava órfã renomeando atomicamente `outbox.lock/`
   para `outbox.lock.recuperacao-<data-hora>-<executor>/`. Renomear
   é a reivindicação: só um executor de recuperação consegue; quem
   falhar porque a trava sumiu/mudou relê a tabela e espera.
b. Dentro da trava renomeada, leia `dono.txt` se existir (executor,
   chave, versão esperada, data/hora do executor que caiu) e releia
   a tabela: identifique a linha pela chave do dono ou, sem dono
   legível, pela linha em EXECUTANDO/PENDENTE cuja versão bate com
   o achado — sem linha identificável, nenhuma transição de versão é
   inventada: registre o achado na ficha da frente e no índice, remova
   a trava renomeada depois do registro e nenhuma linha muda de estado;
   com mais de uma linha em EXECUTANDO, cada uma é conferida na
   superfície e transiciona com a própria versão+1.
c. Confira a superfície real: efeito presente = CONFIRMADO com a
   evidência lida; efeito ausente = PENDENTE; não deu para saber =
   INCERTO. Grave essa transição do mesmo jeito da reivindicação
   normal (arquivo temporário renomeado sobre este outbox), com
   **executor** = executor de recuperação identificado, **versão**
   = versão anterior da linha +1 (sem pular nem reusar) e a
   evidência citando a trava órfã (dono, data/hora, achado na
   superfície). Releia de volta.
d. Só depois da gravação conferida, remova a trava renomeada
   `outbox.lock.recuperacao-.../`. A linha INCERTO continua visível
   aguardando decisão da pessoa ou evidência que resolva — a trava
   sai porque o estado já está gravado, não porque o caso fechou;
   decisão/evidência posterior transiciona a linha de novo
   (versão +1, executor de quem resolveu) pelo procedimento normal.
Nunca remover trava órfã antes de gravar e reler o estado, nunca
executar o efeito de novo a partir da recuperação. Onde a
plataforma/sistema de arquivos não garante a atomicidade da trava, a
promessa reduz por escrito no índice: executor único designado,
reivindicação paralela proibida — Markdown sozinho não garante
exclusividade entre executores simultâneos.

Efeito que cai numa exceção permanente aprovada não entra aqui sem
decisão expressa da pessoa — exceções aprovadas:
{{EXCECOES_APROVADAS}}. Adicionais: {{EXCECOES_ADICIONAIS}}. Pastas
protegidas: {{PASTAS_PROTEGIDAS}}. O mesmo texto em todos os arquivos
governantes, sem remissão no lugar do texto. O outbox impede
duplicar; ele não autoriza.

| Chave única (sha256) | Frente | Ação | Alvo | Estado | Executor | Versão | Evidência (link/recibo/leitura) | Criado em | Confirmado em |
|---|---|---|---|---|---|---|---|---|---|
| (exemplo fictício) 9f2c…(64 hex) | atendimento | responder comentário | perfil do estúdio | CONFIRMADO | agente-exemplo/chat-exemplo | 3 | link da resposta lido de volta | 2026-01-10 21:00 | 2026-01-10 21:02 |

Estados possíveis (tokens técnicos do protocolo, iguais em qualquer
idioma da instalação): `PENDENTE` (registrado, ainda não executado) ·
`EXECUTANDO` (reivindicado por um executor, com executor e versão na
linha) · `CONFIRMADO` (evidência lida de volta) · `INCERTO` (não se
sabe se aconteceu; decisão da pessoa).
