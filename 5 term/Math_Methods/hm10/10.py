import numpy as np
import matplotlib.pyplot as plt

X = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
Y = np.array([0.10, 0.21, 0.43, 0.51, 0.62, 0.81, 1.01, 1.23, 1.47, 1.53, 1.75, 2.25])

Z = np.exp(0.1 * X)
beta_1, beta_0 = np.polyfit(Z, Y, 1)

print("Оценки параметров:")
print(f"beta_0 = {beta_0:.4f}")
print(f"beta_1 = {beta_1:.4f}")
print(f"Уравнение: y = {beta_0:.4f} + {beta_1:.4f} * e^(0.1x)")

plt.figure(figsize=(10, 6))

plt.scatter(X, Y, color='blue', label='Исходные данные')

x_line = np.linspace(min(X), max(X), 100)
y_line = beta_0 + beta_1 * np.exp(0.1 * x_line)

plt.plot(x_line, y_line, color='purple', linewidth=2, label='Экспоненциальная регрессия')

plt.title('Экспоненциальная регрессия', fontsize=14)
plt.xlabel('Переменная X', fontsize=12)
plt.ylabel('Переменная Y', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.show()