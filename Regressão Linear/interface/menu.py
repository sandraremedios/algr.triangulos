import numpy as np
from modelos.regressao import (
    ajustar_exponencial,
    ajustar_linear_simples,
    ajustar_quadratica,
)


def escolher_modelo_regressao(x: np.ndarray, y: np.ndarray) -> dict:
    while True:
        print("\nOpções de Regressão:")
        print("1 - Linear Simples")
        print("2 - Regressão Quadrática")
        print("3 - Regressão Exponencial")
        opcao = input("Escolha uma opção (1-3): ").strip()

        try:
            if opcao == "1":
                return ajustar_linear_simples(x, y)
            if opcao == "2":
                return ajustar_quadratica(x, y)
            if opcao == "3":
                return ajustar_exponencial(x, y)
            print("Opção inválida. Escolha entre 1, 2 ou 3.")
        except ValueError as erro:
            print(f"Não foi possível ajustar esse modelo: {erro}")


def executar_uso_modelo(modelo: dict, nome_funcao: str, variavel: str):
    print("\n--- Utilizar o modelo encontrado ---")
    print("Digite um valor para calcular ou 'sair' para encerrar.")

    while True:
        entrada = input(f"{variavel} = ").strip().lower()
        if entrada in {"sair", "q", "exit", ""}:
            break
        try:
            valor = float(entrada.replace(",", "."))
            resultado = float(modelo["predict"](valor))
            print(f"{nome_funcao}({valor:g}) = {resultado:.6g}")
        except ValueError:
            print("Entrada inválida. Digite um número ou 'sair'.")