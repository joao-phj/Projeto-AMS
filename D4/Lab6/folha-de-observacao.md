# Folha de observação — Laboratório 06

**As quatro perguntas do slide 22, cada uma com a saída ou o tempo que a
sustenta.** Respondidas por escrito, fazem parte da entrega.

**1. Quanto tempo levou do envio até a primeira resposta?**

Menos de 1 segundo — (consulta pública `/health` feita pelo `curl` após o
túnel estar conectado)

&nbsp;

**2. Deixe parado e volte: quanto demorou para acordar?**

Não se aplica — (no roteiro 2 o túnel vive enquanto o comando permanece
rodando; não há estado de hibernação a esperar)

&nbsp;

**3. O que aparece no registro de saída quando algo falha?**

Nenhuma falha foi encontrada. O túnel respondeu externamente com HTTP 200 em
`/health`; a aplicação respondeu com `"banco":"ok"`.

&nbsp;

**4. A rota de saúde acusa o banco, agora que ele está longe?**

( ) acusa  (x) não — o que apareceu em `detalhe`:
`{"api":"ok","banco":"ok"}` · no roteiro 2 o banco continua sendo o serviço
Docker local, alcançado pela conexão configurada no ambiente da máquina.

&nbsp;

**A URL registrada na entrega:** ________________________________
**https://cost-hobbies-merchant-adventure.trycloudflare.com/**
(testada em aba anônima: (x) responde  ( ) não responde)

&nbsp;

---

**E, se você usou uma das camadas de apoio**, ou o roteiro 2 (túnel),
registre aqui qual — sem penalidade nenhuma:

Roteiro 2 — túnel TryCloudflare. A URL é temporária e depende do comando
`cloudflared tunnel --url http://localhost:8000` continuar aberto na máquina.
