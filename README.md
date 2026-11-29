# algr.triangulos
# Programa 2 — Área de Triângulos

Atividade 2 da disciplina de **Álgebra Linear** — Faculdade de Computação, Instituto de Engenharia e Geociências (IEG), Universidade Federal do Oeste do Pará (UFOPA).

Professor: Dr. Breno Tiago

## Descrição

Programa em Python que:

1. Pede ao usuário o número de triângulos.
2. Pede as coordenadas dos três vértices de cada triângulo.
3. Calcula a área de cada triângulo usando **determinante**.
4. Mostra os triângulos em um gráfico.
5. Informa a **área total** (somatória das áreas dos triângulos).

## Fundamentação matemática

Dado um triângulo com vértices $P_1 = (x_1, y_1)$, $P_2 = (x_2, y_2)$ e $P_3 = (x_3, y_3)$, a área é metade do módulo do determinante formado pelos vetores $\overrightarrow{P_1P_2}$ e $\overrightarrow{P_1P_3}$:

$$A = \frac{1}{2}\left|\det\begin{bmatrix} x_2 - x_1 & y_2 - y_1 \\ x_3 - x_1 & y_3 - y_1 \end{bmatrix}\right|$$

Geometricamente, o módulo do determinante é a área do paralelogramo definido pelos dois vetores. O triângulo ocupa metade dele.

A área total é:

$$A_{total} = \sum_{i=1}^{n} A_i$$

## Requisitos

- Python 3.8 ou superior
- [NumPy](https://numpy.org/)
- [Matplotlib](https://matplotlib.org/)

## Instalação

```bash
git clone https://github.com/<seu-usuario>/<seu-repositorio>.git
cd <seu-repositorio>
pip install numpy matplotlib
```

## Como usar

```bash
python programa2.py
```

Digite cada vértice no formato `x y`, com os valores separados por espaço.

### Exemplo de execução

```
Número de triângulos: 2

Triângulo 1
Vértice A (x y): 0 0
Vértice B (x y): 4 0
Vértice C (x y): 0 3
Área do triângulo 1: 6.00

Triângulo 2
Vértice A (x y): 1 1
Vértice B (x y): 5 1
Vértice C (x y): 3 4
Área do triângulo 2: 6.00

Área total: 12.00
```

Em seguida, uma janela do Matplotlib exibe os dois triângulos coloridos, com a legenda de área de cada um e a área total no título.

## Estrutura do projeto

```
.
├── programa2.py   # código-fonte
└── README.md      # documentação
```

## Limitações

- O programa não valida as entradas: digitar algo fora do formato `x y` gera erro.
- Pontos colineares resultam em área igual a zero.

## Autor

Seu nome — Faculdade de Computação, UFOPA
