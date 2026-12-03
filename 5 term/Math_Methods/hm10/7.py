import numpy as np
import matplotlib.pyplot as plt

X = np.array([51, 67, 84, 81, 101, 109, 71, 97, 109, 51, 105, 89])
Y = np.array([25, 30, 43, 44, 57, 58, 43, 46, 62, 45, 55, 45])

k, b = np.polyfit(X, Y, 1)

print(f"Уравнение линейной регрессии: y = {k:.3f}x + {b:.3f}")

plt.figure(figsize=(10, 6))
plt.scatter(X, Y, color='blue', label='Исходные данные')
x_line = np.array([min(X) - 5, max(X) + 5])
y_line = k * x_line + b
plt.plot(x_line, y_line, color='red', label=f'y = {k:.2f}x + {b:.2f}')

plt.title('Линейная регрессия Y на X', fontsize=14)
plt.xlabel('Переменная X', fontsize=12)
plt.ylabel('Переменная Y', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.show()

# X = [51, 67, 84, 81, 101, 109, 71, 97, 109, 51, 105, 89]
# Y = [25, 30, 43, 44, 57, 58, 43, 46, 62, 45, 55, 45]
# n = len(X)

# mean_x = sum(X) / n
# mean_y = sum(Y) / n

# sum_xy = sum(x * y for x, y in zip(X, Y))
# sum_x2 = sum(x**2 for x in X)

# k = (sum_xy / n - mean_x * mean_y) / (sum_x2 / n - mean_x**2)
# b = mean_y - k * mean_x

# print(f"Уравнение: y = {k:.4f} * x + {b:.4f}")