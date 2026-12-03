import numpy as np

def f(x):
    return 5*x[0]**2 - 9*x[0]*x[1] + 4.075*x[1]**2 + x[0]

def gradient(x):
    return np.array([10*x[0] - 9*x[1] + 1, -9*x[0] + 8.15*x[1]])

Q = np.array([
    [10.0, -9.0],
    [-9.0, 8.15]
])

x_cg = np.array([1.0, 1.0])
x_sd = np.array([1.0, 1.0])
epsilon = 3e-7

g_cg = gradient(x_cg)
d_cg = -g_cg
g_sq_cg = g_cg.T @ g_cg

print(f"Стартовая точка: {x_cg}\n")

for k in range(2):
    print(f"------- Итерация {k+1} -------")
    
    Qd_cg = Q @ d_cg
    alpha_cg = g_sq_cg / (d_cg.T @ Qd_cg)
    x_cg_new = x_cg + alpha_cg * d_cg
    g_cg_new = gradient(x_cg_new)
    g_sq_cg_new = g_cg_new.T @ g_cg_new
    beta_cg = g_sq_cg_new / g_sq_cg
    d_cg_new = -g_cg_new + beta_cg * d_cg
    
    g_sd = gradient(x_sd)
    d_sd = -g_sd
    Qd_sd = Q @ d_sd
    alpha_sd = (g_sd.T @ g_sd) / (d_sd.T @ Qd_sd)
    x_sd_new = x_sd + alpha_sd * d_sd
    
    print(f"CG -> alpha = {alpha_cg:.6f}, новая точка x = [{x_cg_new[0]:.6f}, {x_cg_new[1]:.6f}]")
    print(f"SD -> alpha = {alpha_sd:.6f}, новая точка x = [{x_sd_new[0]:.6f}, {x_sd_new[1]:.6f}]")
    
    if np.linalg.norm(g_cg_new) < epsilon:
        print(f"-> CG достиг точности epsilon на итерации {k+1}!")
        
    print("")
    
    x_cg = x_cg_new
    g_cg = g_cg_new
    g_sq_cg = g_sq_cg_new
    d_cg = d_cg_new
    
    x_sd = x_sd_new

print("------- Итог -------")
print(f"Точка минимума (CG): x* = [{x_cg[0]:.6f}, {x_cg[1]:.6f}]")
print(f"Значение функции: f(x*) = {f(x_cg):.6f}")