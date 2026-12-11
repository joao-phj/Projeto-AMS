# Conclusão — meu agente melhorou? (Laboratório 06)

Conjunto: ../../D3/AO1/acertos.csv · 60 casos pareados · semente 20260901

A demonstração fixa do laboratório ilustra 40 casos em que ambas acertam;
estes dados reais têm 47 casos nessa casa.

Os números que a frase precisa (slide 10 do D3-E4), já medidos:

- tabela (slide 8): ambos acertam 47; só linha_de_base 0; só variante_b 2; ambos erram 11
- pares discordantes: 2 (2 favoráveis a variante_b, 0 favoráveis a linha_de_base)
- teste pareado: binomial_exato (p = 0.5000) — escolhido porque 2 < 25 discordantes
- diferença observada: variante_b +3.33 pontos percentuais sobre linha_de_base
- intervalo da diferença, 95%: [+0.00; +8.33] pontos
- desfecho (slide 9): O INTERVALO INCLUI O ZERO — os dados são compatíveis com não haver diferença: não trocar de versão; decidir se vale ampliar o conjunto. (incluir o zero NÃO prova que as versões são iguais — com esta amostra, não se distingue.)

## A frase de conclusão defensável (slide 10)

As quatro peças: (1) a diferença observada, com a unidade; (2) o
intervalo, com o nível; (3) sobre quantos casos, e como obtidos;
(4) o que isso permite ou não permite decidir. O formato está no
slide 11. Escreva a SUA frase, com os números acima:

R: B teve 3,33 pontos percentuais a mais, IC 95% [0,00; +8,33], sobre 60 casos
pareados obtidos pela avaliação das duas variantes na mesma ordem; o teste
binomial exato deu p = 0,5000 com 2 pares discordantes. O intervalo inclui
zero e o resultado não permite afirmar melhora nem piora: não se deve trocar
a variante A pela B com esta amostra. É necessária a ampliação do conjunto
para confirmar uma melhoria pequena.**
