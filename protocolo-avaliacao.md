# Protocolo de Avaliação do AMS

## 1. Métrica primária

A métrica primária é a taxa de acerto da decisão, calculada como o número de
casos em que a ação do agente coincide com `acao_correta`, dividido pelo número
total de casos avaliados. Cada caso recebe apenas um acerto ou erro:

`acerto = 1 se decisão == acao_correta; caso contrário, 0`.

Ela é calculada sobre o conjunto de 60 casos rotulados do AMS
(`D3/AO1/casos-ams-60.csv`). Limiar de aceitação: não há substituição automática
por um valor isolado; uma nova variante só substitui a atual quando a comparação
pareada permitir uma melhoria relevante sem conflito com custo e segurança.
A linha de base A obteve 47/60 = 78,33%; a variante B obteve 49/60 = 81,67%.

## 2. Métricas secundárias

- **Custo por caso:** soma de custos operacionais das ações emitidas dividida por
  60. Na comparação atual, `seguir_operando` custa 0, `inspecionar_antes_de_operar`
  custa 2 e `parar_para_manutencao` custa 5 unidades monetárias sintéticas por
  caso. Os custos representam ordem de intervenção, não valor contábil real.
  A: 112/60 = 1,87 unidades/caso; B: 116/60 = 1,93 unidades/caso.
- **Latência:** tempo medido por decisão com `time.perf_counter()`, convertido
  para microssegundos. São reportados p50 e p95 sobre 3000 decisões
  (50 execuções de cada um dos 60 casos). A obteve p50 = 0,3 µs e p95 = 0,5 µs.
- **Qualidade específica do domínio:** taxa de falha não prevenida, definida como
  casos em que `falhou_depois = 1` e o agente decidiu `seguir_operando`, divididos
  pelos 20 casos que falharam no conjunto. A deixou 4/20 falhas sem prevenção
  (20%); B deixou 2/20 (10%). Também são monitoradas falsas intervenções:
  10 casos sem falha receberam parada ou inspeção em ambas as variantes.

## 3. Unidade experimental e não determinismo

A unidade experimental é **um caso de manutenção**, representado por uma linha
do CSV. Repetições da mesma entrada não são somadas como observações independentes:
a métrica por caso é 0 ou 1. Há uma única execução por caso em cada variante;
a combinação é binária e não envolve média ou maioria. Portanto, temperatura,
semente aleatória e número de repetições não se aplicam à implementação atual:
ambas as regras são determinísticas e não usam amostragem nem geração aleatória.

Com os 60 casos em ordem cronológica, o estado interno acumula falhas observadas
por família. Assim, decisões consecutivas estão relacionadas pelo estado da
frota e casos diferentes não são totalmente independentes no sentido estrito.
Cada resultado ainda fornece uma unidade distinta para o teste pareado, porque
A e B são aplicadas às **mesmas entradas**. O relatório não trata execuções
repetidas do mesmo caso como pares adicionais. Antes da inferência, isso limita
a generalização para novos períodos e famílias não representadas.

Pseudorreplicação é proibida: 60 casos × 5 execuções não seriam 300 casos
independentes. A métrica por caso continua sendo um único resultado agregado.

## 4. Conjunto de avaliação

O conjunto atual contém 60 casos rotulados, incluindo C01 a C30 da reserva da D2
e C31 a C60 da ampliação criada para a AO1. Os casos foram anotados com
`acao_correta`, data, máquina, idade, temperatura, vibração, horas desde
manutenção e desfecho posterior. A ordem cronológica é preservada porque o
estado interno usa falhas observadas.

Na D7, o conjunto deve ser ampliado com entradas novas de operação real ou
dados sintéticos claramente separados do conjunto atual. Deve haver um conjunto
de espera final, que não participe de ajuste de limiares, treinamento nem
escolha de regras. Para evitar vazamento, a divisão será feita por caso/tempo
antes de qualquer ajuste: não serão usados casos repetidos ou versões de uma
mesma entrada nos dois conjuntos. O conjunto de espera também não pode
compartilhar máquinas, ordens ou registros derivados do mesmo evento com o
conjunto de calibração.

## 5. Procedimento de comparação

O desenho é pareado: A e B são avaliadas sobre os mesmos 60 casos, na mesma
ordem. A unidade de comparação é o par de acertos `(A, B)`.

A tabela observada foi:

|                  | B acertou | B errou |
|------------------|----------:|--------:|
| **A acertou**    |        47 |       0 |
| **A errou**      |         2 |      11 |

Houve 2 pares discordantes, abaixo do limiar exato de 25. Foi usado o teste
binomial exato bilateral, com nível de significância de 5%. Resultado:
`p = 0,5000`; diferença B menos A = +3,33 pontos percentuais.

O intervalo da diferença foi obtido por reamostragem com 10.000 sorteios, com
reposição e semente 20260901, nível de 95%: `[0,00; +8,33]` pontos percentuais.
O intervalo é reportado uma vez para a diferença, não como dois intervalos
separados.

## 6. Tamanho de amostra necessário

Para uma melhoria mínima de interesse de 5 pontos percentuais, poder de 80%,
significância bilateral de 5% e taxa de base observada de 78,33%, a conta
para correlação pareada de 0,70 exigiu aproximadamente 300 casos pareados.
No desenho não pareado, foram necessários aproximadamente 972 casos por
variante, ou 1944 avaliações no total.

Com 60 casos pareados, o poder aproximado para detectar 5 pontos foi de 23,56%
pareado e 10,26% independente. Esse conjunto não compra poder suficiente para
decidir uma melhoria tão pequena. Vale ampliar até pelo menos 300 pares para
buscar 5 pontos com poder nominal de 80%; melhorias menores que esse salto
devem ser tratadas como indiscrimináveis na prática sem amostra ainda maior.

## 7. Critério de decisão

Uma nova variante substitui a atual somente se:

1. o teste pareado definido no item 5 rejeitar a igualdade no nível de 5%;
2. o limite inferior do IC 95% da diferença estiver acima de zero;
3. o ganho não causar custo médio ou taxa de falsa intervenção incompatível
   com as restrições do domínio; e
4. o conjunto tiver poder suficiente para o efeito mínimo declarado.

Frase de conclusão atual:

**B teve 3,33 pontos percentuais a mais, IC 95% [0,00; +8,33], sobre 60 casos
pareados obtidos pela avaliação das duas variantes na mesma ordem; o teste
binomial exato deu p = 0,5000 com 2 pares discordantes. O intervalo inclui
zero e o resultado não permite afirmar melhora nem piora: não se deve trocar
a variante A pela B com esta amostra. É necessária a ampliação do conjunto
para confirmar uma melhoria pequena.**

## 8. Riscos de medição

- **Rotulagem imperfeita:** `acao_correta` é construída pelo projeto padrão
  e não representa necessariamente decisões reais. Mitigação: revisão humana
  independente de casos controversos e registro da origem do rótulo.
- **Vazamento temporal:** ajustar limiares ao mesmo conjunto usado na avaliação
  superestima o desempenho. Mitigação: dividir por tempo e manter conjunto
  de espera.
- **Dependência entre decisões:** o estado interno acumula falhas recentes por
  família, então o mesmo conjunto não é uma amostra perfeitamente independente.
  Mitigação: usar o teste pareado, preservar a ordem cronológica e avaliar
  também blocos temporais separados.
- **Representatividade:** muitos casos são reservados ou sintéticos do gabarito,
  não dados reais de uma planta. Mitigação: ampliar com dados de operação real
  e declarar a fonte em cada lote.
- **Extremos rotulados:** máquinas antigas ou com manutenção atrasada podem ser
  casos raros ou selecionados. Mitigação: manter os extremos na avaliação atual,
  documentar sua origem e analisar sensibilidade removendo-os em uma análise
  secundária.
- **Vazamento por máquina:** várias linhas podem pertencer à mesma família ou
  ativo. Mitigação: futura divisão por máquina/ativo, não apenas por linha.
- **Custo simplificado:** as unidades 0/2/5 não são custos monetários observados.
  Mitigação: substituir pelos custos reais de parada, inspeção e falha antes da
  implantação.
- **Latência do ambiente:** 0,3–0,5 µs mede apenas a decisão local, não rede,
  sensores ou interface. Mitigação: medir no ambiente completo na D4.
