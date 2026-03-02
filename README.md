# Perdido na Ilha

Este projeto apresenta um programa em **Python** que simula caminhos percorridos em uma ilha representada por uma matriz 10x10. Cada célula da matriz possui um custo associado, e o objetivo é comparar diferentes estratégias de caminhada, analisando o custo total acumulado.

---

## Funcionalidades

* **Geração da ilha:** Cria uma matriz 10x10 com valores de custo para cada célula a partir de uma string de entrada codificada.
* **Exibição do mapa:** Imprime a matriz inicial com os custos de cada terreno.
* **Caminho Fixo:** Simula uma trajetória predeterminada e mostra o estado da matriz a cada 5 passos.
* **Caminhada Aleatória:** Simula caminhos aleatórios, gerando movimentos aleatórios entre “subir” ou “avançar”, mostrando o custo total ao final.
* **Caminhada Gulosa:** Implementa uma estratégia gulosa, escolhendo sempre o movimento de menor custo entre subir ou avançar, e imprime a matriz a cada 5 passos.
* **Visualização do custo acumulado:** Mostra o custo total das diferentes estratégias ao final de cada simulação.

---

## Tecnologias Utilizadas

* **Python 3:** Linguagem utilizada para toda a lógica do programa.
* **Biblioteca random:** Para geração de movimentos aleatórios na caminhada aleatória.

---

## Como Executar o Projeto

1. Clone o repositório:
   ```bash
   git clone https://github.com/seu-usuario/simulacao-caminhos-ilha.git
