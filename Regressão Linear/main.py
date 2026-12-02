from dados.entrada import ler_dados_regressao
from graficos.visualizacao import plotar_pontos, plotar_regressao
from interface.menu import escolher_modelo_regressao, executar_uso_modelo
from modelos.regressao import calcular_r2


def main():
    try:
        x, y, nome_funcao, variavel = ler_dados_regressao()
        plotar_pontos(x, y, nome_funcao, variavel)

        modelo = escolher_modelo_regressao(x, y)
        equacao = modelo["format_eq"](nome_funcao, variavel)
        r2 = calcular_r2(y, modelo["predict"](x))

        print(f"\nEquação: {equacao}")
        print(f"R²: {r2:.4f}")

        plotar_regressao(x, y, modelo["predict"], equacao, nome_funcao, variavel)
        executar_uso_modelo(modelo, nome_funcao, variavel)
    except KeyboardInterrupt:
        print("\nExecução interrompida pelo usuário.")

if __name__ == "__main__":
    main()