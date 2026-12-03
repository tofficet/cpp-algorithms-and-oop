import numpy as np

def f(x):
    return 5*x[0]**2 - 9*x[0]*x[1] + 4.075*x[1]**2 + x[0]

def gradient(x):
    df_dx1 = 10*x[0] - 9*x[1] + 1
    df_dx2 = -9*x[0] + 8.15*x[1]
    return np.array([df_dx1, df_dx2])

Q = np.array([
    [10.0, -9.0],
    [-9.0, 8.15]
])

x = np.array([1.0, 1.0])
epsilon = 3e-6
max_iter = 10000

print(f"Стартовая точка: x = {x}")
print(f"Значение функции: f(x) = {f(x):.6f}\n")

for k in range(max_iter):
    g = gradient(x)
    norm_g = np.linalg.norm(g)
    
    if norm_g < epsilon:
        print(f"--- Сходимость достигнута! ---")
        break
        
    d = -g
    
    numerator = np.dot(g, g)
    denominator = g.T @ Q @ g
    alpha = numerator / denominator
    
    x = x + alpha * d

print(f"Количество итераций: {k}")
print(f"Найденная точка минимума: x* = [{x[0]:.6f}, {x[1]:.6f}]")
print(f"Минимальное значение функции: f(x*) = {f(x):.6f}")
print(f"Норма градиента в конце: {norm_g:.2e}")