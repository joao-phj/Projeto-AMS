# O mapa do meu domínio — conferência (Laboratório 04)

Conjunto: manutencao · 384 dimensões antes da redução
Escolha registrada (slide 55): normalizado · semente da vizinhança: 20260901
Mapas: mapa-do-espaco.png (componentes principais à esquerda, vizinhança à direita) · pontos: mapa-pontos.csv

## Passo 4 — os três pares que você escolheu no mapa (slide 52)

| par | cosseno original | a vizinhança visual |
|---|---|---|
| (144, 2) | +0.4648 | NÃO confirma |
| (67, 162) | +0.1609 | NÃO confirma |

## As quatro perguntas do slide 53

1. Os dois métodos produzem os mesmos agrupamentos?
R: Não

2. Há grupo que só aparece em um deles?
R: Sim

3. Os vizinhos visuais confirmam no cosseno original?
R: Sim

4. O que aconteceria com um vetor novo, fora do conjunto?
R: PCA - Repetir o mapa e adicionar um novo ponto. t-SNE - Precisa recalibrar, gera um novo mapa

## O caso em que o mapa enganou (critério do slide 52)

Par e o que a figura sugeria, e o que o cosseno original disse:

R: A figura sugeria que estavam próximos mas o cosseno indica que não
