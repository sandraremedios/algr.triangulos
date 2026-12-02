import numpy as np

def _extrair_nome_funcao(nome_informado: str) -> str:
    texto = nome_informado.strip()
    if "(" in texto:
        texto = texto.split("(", 1)[0].strip()
    return texto or "f"

def ler_dados_regressao():
    while True:
        try:
            qtd_pontos = int(input("Digite o número de pontos: ").strip())
            if qtd_pontos >= 2:
                break
            print("Informe pelo menos 2 pontos.")
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")

    nome_raw = input("Nome da função (ex.: f(x)): ").strip()
    variavel = input("Variável independente (ex.: x): ").strip() or "x"
    nome_funcao = _extrair_nome_funcao(nome_raw)

    xs = []
    ys = []
    print(f"Insira os {qtd_pontos} pares ({variavel}, y):")

    for i in range(qtd_pontos):
        while True:
            try:
                partes = input(f"Ponto {i + 1} [{variavel} y]: ").replace(",", " ").split()
                if len(partes) != 2:
                    raise ValueError
                x_val = float(partes[0])
                y_val = float(partes[1])
                xs.append(x_val)
                ys.append(y_val)
                break
            except ValueError:
                print("Digite dois valores numéricos separados por espaço ou vírgula (ex.: 2 5.4).")

    return (
        np.array(xs, dtype=float),
        np.array(ys, dtype=float),
        nome_funcao,
        variavel,
    )