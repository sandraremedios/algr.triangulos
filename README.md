# algr.triangulos
Digite cada vértice no formato x y, com os valores separados por espaço.

Exemplo de execução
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

Em seguida, uma janela do Matplotlib exibe os dois triângulos coloridos, com a legenda de área de cada um e a área total no título.

Estrutura do projeto
.
├── programa2.py   # código-fonte
└── README.md      # documentação
Limitações
O programa não valida as entradas: digitar algo fora do formato x y gera erro.
Pontos colineares resultam em área igual a zero.
