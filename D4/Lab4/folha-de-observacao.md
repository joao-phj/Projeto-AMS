# Folha de observação — Laboratório 04

**As quatro perguntas do slide 10, cada uma com a resposta da rota colada.**
Respondidas por escrito, fazem parte da entrega.

**1. A documentação automática mostra os seus dois modelos?**

(x) sim  ( ) não — os nomes dos dois modelos que o `/docs` mostra:
Caso e Decisao

&nbsp;

**2. Derrube o banco: a rota de saúde acusa em quantos segundos?**

0 s — (é o número que o `teste-lab04.py` imprime com destaque no passo 4;
este é o número que o segundo sábado usa)

&nbsp;

**3. Envie uma entrada gigante. O que acontece?**

```json
HTTP 422
{"detail":[{"type":"string_too_long","loc":["body","texto"],"msg":"String should have at most 10000 characters","input":"...","ctx":{"max_length":10000}}]}
```

É aceitável em um serviço publicado: o limite protege o serviço contra
entradas excessivamente grandes e informa claramente como corrigir o tamanho
do campo.

&nbsp;

**4. Envie um campo com o tipo errado. A mensagem ajuda?**

```json
HTTP 422
{"detail":[{"type":"int_parsing","loc":["body","prioridade"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"alta"}]}
```

Sim. Quem recebe a mensagem consegue saber que o campo `prioridade`, dentro de
`body`, deve ser enviado como inteiro em vez de texto.

&nbsp;

---

**E, se você usou uma das camadas de apoio**, ou a rota gravada da pasta
`gravado/`, registre aqui qual — sem penalidade nenhuma:

&nbsp;
