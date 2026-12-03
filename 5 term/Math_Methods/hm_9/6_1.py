import numpy as np

Q1 = np.array([
    [12, 8, 7, 6],
    [8, 12, 8, 7],
    [7, 8, 12, 8],
    [6, 7, 8, 12]
])

Q2 = np.array([
    [3, 2, 1, 0],
    [2, 3, 2, 1],
    [1, 2, 3, 2],
    [0, 1, 2, 3]
])

Q3 = np.array([
    [2, 1, 0, 0],
    [1, 2, 1, 0],
    [0, 1, 2, 1],
    [0, 0, 1, 2]
])

Q4 = np.eye(4)

Q = np.block([
    [Q1, Q2, Q3, Q4],
    [Q2, Q1, Q2, Q3],
    [Q3, Q2, Q1, Q2],
    [Q4, Q3, Q2, Q1]
])

b = -np.array([1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0], dtype=float)

def conjugate_gradient(Q, b, tol=1e-8, max_iter=20):
    n = len(b)
    x = np.zeros(n)
    g = Q @ x + b 
    d = -g
    g_norm_sq = g.T @ g
    
    for k in range(max_iter):
        if np.sqrt(g_norm_sq) < tol:
            break
            
        Qd = Q @ d
        alpha = g_norm_sq / (d.T @ Qd)
        x = x + alpha * d
        g_new = g + alpha * Qd
        g_new_norm_sq = g_new.T @ g_new
        beta = g_new_norm_sq / g_norm_sq
        d = -g_new + beta * d
        g = g_new
        g_norm_sq = g_new_norm_sq
        
    f_val = 0.5 * x.T @ Q @ x + b.T @ x
    return x, f_val

x_opt, f_opt = conjugate_gradient(Q, b)

print(f"f(x*) = {f_opt:.8f}")
print(np.round(x_opt, 4))