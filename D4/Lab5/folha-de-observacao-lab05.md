# Folha de observação — Laboratório 05

**As quatro perguntas do slide 28, cada uma com o número que a sustenta.**
Respondidas por escrito, fazem parte da entrega.

**1. Qual é maior: a diferença entre p50 ou entre p95?**

p50: local 6124.5 ms × api 1023.0 ms  ·  p95: local 11727.2 ms × api 25654.3 ms
A diferença maior está no ( ) p50  (x) p95

&nbsp;

**2. O que aconteceu com a memória da máquina durante a execução?**

Memória em uso antes: não medida nesta execução · durante a rota local: não medida nesta execução · durante a rota
da API: não medida nesta execução

Não foi possível medir a memória ao vivo porque não havia Docker ativo nem chave Gemini configurada nesta
sessão. Foi usada a rota gravada. A máquina das gravações tinha 64 GB de RAM, mas o consumo antes/durante
não foi registrado na procedência fornecida.

&nbsp;

**3. A qualidade das respostas foi distinguível, no seu domínio?**

P01 — local: "Esta queixa é classificada como uma reclamação, pois indica que o cliente está enfrentando um
problema com o veículo (pedal duro) após trocar a embreagem."

P01 — API: "Trata-se de uma **reclamação**. O cliente expressa insatisfação com um serviço prestado (a troca
da embreagem), pois o problema inicial persistiu."

Nas duas respostas, a classificação e o motivo estão corretos. Também há pequenas diferenças de redação, mas
não existe evidência suficiente para afirmar que um modelo é globalmente melhor. Apenas vinte perguntas não
decidem qualidade nem significância estatística; seria necessário um critério de qualidade definido,
avaliação com mais casos e várias respostas por pergunta.

&nbsp;

**4. Com que premissa de concorrência você mediu?**

(x) uma chamada por vez  ( ) várias: ______
Esta é a seção 4 do PROTOCOLO.md. Um número de latência sem premissa de concorrência não significa nada.

Rota gravada do laboratório, usando ambas as gravações reais da máquina fornecida:
Windows 10 Pro (build 19045), i7-12700KF, 64 GB de RAM, Docker Engine 29.7.2.

---

**E, se você usou uma das camadas de apoio**, ou a rota gravada da pasta
`gravado/`, registre aqui qual — sem penalidade nenhuma:

&nbsp;
