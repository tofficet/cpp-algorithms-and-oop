import numpy as np
import matplotlib.pyplot as plt

X = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
Y = np.array([2.11, 2.45, 2.61, 2.73, 2.75, 2.81, 2.87, 2.91, 2.96, 3.03, 3.05, 3.12])

Z = np.log(X)
beta_1, beta_0 = np.polyfit(Z, Y, 1)

print("Оценки параметров:")
print(f"beta_0 = {beta_0:.4f}")
print(f"beta_1 = {beta_1:.4f}")
print(f"Уравнение: y = {beta_1:.4f} * ln(x) + {beta_0:.4f}")

plt.figure(figsize=(10, 6))

plt.scatter(X, Y, color='blue', label='Исходные данные')

x_line = np.linspace(min(X), max(X), 100)
y_line = beta_1 * np.log(x_line) + beta_0

plt.plot(x_line, y_line, color='green', linewidth=2, label='Логарифмическая регрессия')

plt.title('Логарифмическая регрессия', fontsize=14)
plt.xlabel('Переменная X', fontsize=12)
plt.ylabel('Переменная Y', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.show()