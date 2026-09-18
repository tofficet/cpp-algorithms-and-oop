import numpy as np
import matplotlib.pyplot as plt

X = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9], dtype=float)
Y = np.array([88.2, 79.3, 79.1, 77.2, 63.1, 56.3, 55.0, 54.2, 49.1])

n = len(X)

sum_x = np.sum(X)
sum_y = np.sum(Y)
sum_xy = np.sum(X * Y)
sum_x2 = np.sum(X ** 2)

b1 = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x ** 2)
b0 = (sum_y - b1 * sum_x) / n

print("Результаты МНК (ручной расчёт):")
print(f"b0 = {b0:.6f}")
print(f"b1 = {b1:.6f}")

Y_pred = b0 + b1 * X

b1_lib, b0_lib = np.polyfit(X, Y, 1)

print("\nРезультаты numpy.polyfit():")
print(f"b0 = {b0_lib:.6f}")
print(f"b1 = {b1_lib:.6f}")

print("\nРазница коэффициентов:")
print(f"|b0 - b0_lib| = {abs(b0 - b0_lib):.10f}")
print(f"|b1 - b1_lib| = {abs(b1 - b1_lib):.10f}")

plt.figure(figsize=(9, 6))
plt.scatter(X, Y, color='red', s=70, label='Исходные точки', zorder=3)
plt.plot(X, Y_pred, color='blue', linewidth=2,
         label=f'МНК: y = {b0:.3f} + ({b1:.3f})x')

plt.title('Линейная регрессия методом наименьших квадратов')
plt.xlabel('X')
plt.ylabel('Y')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.tight_layout()
plt.show()