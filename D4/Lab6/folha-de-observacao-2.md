# Folha de observação 2 — Laboratório 06

**Registro da segunda medição do processo de publicação.**

**1. Quanto tempo levou do envio até a primeira resposta?**

2 min 17 s — (do `Deploy` à primeira resposta da rota de saúde)

&nbsp;

**2. Deixe parado e volte: quanto demorou para acordar?**

25,697 s — o serviço foi deixado parado por 15 minutos. A primeira chamada
de despertar respondeu com HTTP 200 em 25,697 s; o tempo até o primeiro byte
foi 25,694 s. O JSON mantido foi
`{"pronto":false,"detalhe":{"api":"ok","banco":"falhou"}}`.

&nbsp;

**3. O que aparece no registro de saída quando algo falha?**

Nenhuma falha de construção foi encontrada. A verificação externa respondeu
com HTTP 200 em `/health`; o banco ausente ou inacessível aparece no JSON
como `"banco":"falhou"`. Os registros do provedor continuam sendo o único
instrumento de diagnóstico para falhas de construção ou inicialização.

&nbsp;

**4. A rota de saúde acusa o banco, agora que ele está longe?**

(x) acusa  ( ) não — o que apareceu em `detalhe`:
`{"api":"ok","banco":"falhou"}` · onde se ajusta: na seção Environment do
Render, cadastrando `BANCO_URL` com a conexão do banco gerenciado (não no código)

&nbsp;

**A URL registrada na entrega:** https://projeto-ams.onrender.com/
(testada em aba anónima: (x) responde  ( ) não responde)

&nbsp;

---

**E, se você usou uma das camadas de apoio**, ou o roteiro 2 (túnel),
registre aqui qual — sem penalidade nenhuma:

Roteiro 1 — Render

