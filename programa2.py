import numpy as np
import matplotlib.pyplot as plt

n = int(input("Número de triângulos: "))
area_total = 0

for i in range(1, n + 1):
    print(f"\nTriângulo {i}")
    pontos = []
    for nome in "ABC":
        x, y = map(float, input(f"Vértice {nome} (x y): ").split())
        pontos.append([x, y])

    p1, p2, p3 = np.array(pontos)

    # Área = |det| / 2
    area = abs(np.linalg.det(np.array([p2 - p1, p3 - p1]))) / 2
    area_total += area
    print(f"Área do triângulo {i}: {area:.2f}")

    # Desenha o triângulo
    xs = [p[0] for p in pontos] + [pontos[0][0]]
    ys = [p[1] for p in pontos] + [pontos[0][1]]
    plt.fill(xs, ys, alpha=0.4, label=f"T{i} (área = {area:.2f})")
    plt.plot(xs, ys, "o-")

print(f"\nÁrea total: {area_total:.2f}")

plt.title(f"Área total = {area_total:.2f}")
plt.xlabel("x")
plt.ylabel("y")
plt.axis("equal")
plt.grid(True)
plt.legend()
plt.show()
