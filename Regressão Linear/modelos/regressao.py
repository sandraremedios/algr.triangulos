import numpy as np

def ajustar_linear_simples(x: np.ndarray, y: np.ndarray) -> dict:
    # f(x) = a + bx
    A = np.column_stack([np.ones_like(x), x])
    coef, _, _, _ = np.linalg.lstsq(A, y, rcond=None)
    a, b = coef

    return {
        "tipo": "Linear Simples",
        "params": (float(a), float(b)),
        "predict": lambda val: float(a) + float(b) * np.asarray(val, dtype=float),
        "format_eq": lambda fn, var: f"{fn}({var}) = {a:.6g} + ({b:.6g})·{var}",
    }

def ajustar_quadratica(x: np.ndarray, y: np.ndarray) -> dict:
    # f(x) = a + bx + cx^2
    A = np.column_stack([np.ones_like(x), x, x**2])
    coef, _, _, _ = np.linalg.lstsq(A, y, rcond=None)
    a, b, c = coef

    return {
        "tipo": "Regressão Quadrática",
        "params": (float(a), float(b), float(c)),
        "predict": lambda val: (
            float(a)
            + float(b) * np.asarray(val, dtype=float)
            + float(c) * (np.asarray(val, dtype=float) ** 2)
        ),
        "format_eq": lambda fn, var: (
            f"{fn}({var}) = {a:.6g} + ({b:.6g})·{var} + ({c:.6g})·{var}²"
        ),
    }

def ajustar_exponencial(x: np.ndarray, y: np.ndarray) -> dict:
    # f(x) = a * e^(bx)  =>  ln(y) = ln(a) + bx
    if np.any(y <= 0):
        raise ValueError("A regressão exponencial requer todos os valores de y > 0.")

    ln_y = np.log(y)
    A = np.column_stack([np.ones_like(x), x])
    coef, _, _, _ = np.linalg.lstsq(A, ln_y, rcond=None)
    ln_a, b = coef
    a = np.exp(ln_a)

    return {
        "tipo": "Regressão Exponencial",
        "params": (float(a), float(b)),
        "predict": lambda val: float(a) * np.exp(float(b) * np.asarray(val, dtype=float)),
        "format_eq": lambda fn, var: f"{fn}({var}) = {a:.6g} · e^({b:.6g}·{var})",
    }

def calcular_r2(y_real: np.ndarray, y_previsto: np.ndarray) -> float:
    ss_res = np.sum((y_real - y_previsto) ** 2)
    ss_tot = np.sum((y_real - np.mean(y_real)) ** 2)
    if ss_tot == 0:
        return 1.0
    return float(1.0 - (ss_res / ss_tot))