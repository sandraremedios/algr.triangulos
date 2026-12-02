import matplotlib.pyplot as plt
import numpy as np


def plotar_pontos(x: np.ndarray, y: np.ndarray, nome_funcao: str, variavel: str):
    plt.figure(figsize=(7, 4.5))
    plt.scatter(x, y, color="#1f77b4", label="Pontos")
    plt.title(f"Pontos — {nome_funcao}({variavel})")
    plt.xlabel(variavel)
    plt.ylabel(f"{nome_funcao}({variavel})")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.show()


def plotar_regressao(
    x: np.ndarray,
    y: np.ndarray,
    predict,
    equacao: str,
    nome_funcao: str,
    variavel: str,
):
    x_min, x_max = float(np.min(x)), float(np.max(x))
    margem = (x_max - x_min) * 0.1 if x_max != x_min else 1.0
    x_curva = np.linspace(x_min - margem, x_max + margem, 300)
    y_curva = predict(x_curva)

    plt.figure(figsize=(7.5, 5))
    plt.scatter(x, y, color="#1f77b4", zorder=3, label="Pontos")
    plt.plot(x_curva, y_curva, color="#d62728", linewidth=2, zorder=2, label="Regressão")
    plt.title(equacao)
    plt.xlabel(variavel)
    plt.ylabel(f"{nome_funcao}({variavel})")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.show()