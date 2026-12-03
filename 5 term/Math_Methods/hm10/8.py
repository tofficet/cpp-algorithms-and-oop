import numpy as np
import matplotlib.pyplot as plt

X = np.array([0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0])
Y = np.array([0.4, 0.3, 1.0, 1.7, 2.1, 3.4, 4.1, 5.8, 7.7, 9.4, 11.4, 13.6, 15.6, 18.6, 21.2, 24.1])

beta_2, beta_1, beta_0 = np.polyfit(X, Y, 2)

print(f"Оценки параметров:")
print(f"beta_0 = {beta_0:.3f}")
print(f"beta_1 = {beta_1:.3f}")
print(f"beta_2 = {beta_2:.3f}")
print(f"Уравнение: y = {beta_2:.3f}x^2 + {beta_1:.3f}x + {beta_0:.3f}")

plt.figure(figsize=(10, 6))

plt.scatter(X, Y, color='blue', label='Исходные данные')

x_line = np.linspace(min(X), max(X), 100)
y_line = beta_2 * x_line**2 + beta_1 * x_line + beta_0

plt.plot(x_line, y_line, color='red', linewidth=2, label='Квадратичная регрессия')

plt.title('Квадратичная регрессия (парабола)', fontsize=14)
plt.xlabel('Переменная X', fontsize=12)
plt.ylabel('Переменная Y', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.show()