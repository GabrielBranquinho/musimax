<!--
COMO USAR: copie para ~/workspace/musimax-estado/outbox.md na instalação.
É o registro de intenções de efeito externo que não pode duplicar nem sumir
(publicar, responder, candidatar, enviar). Apague este bloco da cópia.
-->

# Outbox — efeitos externos que não podem duplicar

Regra: **antes** do efeito, registre a intenção com chave única
(hash de frente + ação + alvo + conteúdo). **Depois** do efeito, confirme
com evidência lida de volta da superfície real (link, recibo, leitura).
Caiu no meio: releia a superfície real — efeito lá = CONFIRMADO sem repetir;
efeito ausente = volta a PENDENTE; não deu para saber = **INCERTO** visível,
aguardando decisão da pessoa. Nunca repetição cega, nunca "tudo bem" por
omissão. Só um executor reivindica cada linha (anote quem reivindicou).

Efeito que cai numa exceção permanente não entra aqui sem decisão
expressa da pessoa — exatamente estas 6: (1) gastar qualquer valor;
(2) comercial, proposta ou sensível; (3) excluir ou cancelar;
(4) falar por você fora do texto aprovado; (5) tornar público o que é
privado; (6) reescrever histórico — mais as adicionais registradas no
AGENTS.md, se houver. O outbox impede duplicar; ele não autoriza.

| Chave única | Frente | Ação | Alvo | Estado | Evidência (link/recibo/leitura) | Criado em | Confirmado em |
|---|---|---|---|---|---|---|---|
| (exemplo fictício) a1b2c3 | atendimento | responder comentário | perfil do estúdio | CONFIRMADO | link da resposta lido de volta | 2026-01-10 21:00 | 2026-01-10 21:02 |

Estados possíveis: `PENDENTE` (registrado, ainda não executado) ·
`EXECUTANDO` (reivindicado por um executor) · `CONFIRMADO` (evidência lida
de volta) · `INCERTO` (não se sabe se aconteceu; decisão da pessoa).
