import numpy as np
import matplotlib.pyplot as plt

X = np.array([2.11, 2.45, 2.61, 2.73, 2.75, 2.81, 2.87, 2.91, 2.96, 3.03, 3.05, 3.12])
Y = np.array([0.10, 0.21, 0.43, 0.51, 0.62, 0.81, 1.01, 1.23, 1.47, 1.53, 1.75, 2.25])

A = np.column_stack((np.ones(len(X)), X, np.sin(8 * X)))

beta, _, _, _ = np.linalg.lstsq(A, Y, rcond=None)

beta_0, beta_1, beta_2 = beta

print("Оценки параметров:")
print(f"beta_0 = {beta_0:.4f}")
print(f"beta_1 = {beta_1:.4f}")
print(f"beta_2 = {beta_2:.4f}")
print(f"Уравнение: y = {beta_0:.4f} + {beta_1:.4f}x + {beta_2:.4f}sin(8x)")

plt.figure(figsize=(10, 6))
plt.scatter(X, Y, color='blue', label='Исходные данные')

x_line = np.linspace(min(X), max(X), 200)
y_line = beta_0 + beta_1 * x_line + beta_2 * np.sin(8 * x_line)

plt.plot(x_line, y_line, color='orange', linewidth=2, label='Модель с синусом')

plt.title('Регрессия с синусоидальной компонентой', fontsize=14)
plt.xlabel('Переменная X', fontsize=12)
plt.ylabel('Переменная Y', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.show()