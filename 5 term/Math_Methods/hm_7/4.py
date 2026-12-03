import numpy as np

def norm_inf(x):
    return np.max(np.abs(x))

def norm_1(x):
    return np.sum(np.abs(x))

def norm_2l(x, l=1):
    return np.sum(np.abs(x)**(2*l))**(1.0/(2*l))

def get_norm(x, norm_type):
    if norm_type == 'inf':
        return norm_inf(x)
    elif norm_type == '1':
        return norm_1(x)
    elif norm_type == '2l':
        return norm_2l(x, l=1)
    else:
        raise ValueError("Неизвестный тип нормы")

def func_value(A, f, y):
    return np.dot(A @ y, y) - 2 * np.dot(f, y)

def steepest_descent(A, f, tol, y0=None, norm_type='2l', max_iter=10000, verbose=False):
    n = len(f)
    y = np.zeros(n) if y0 is None else np.array(y0, dtype=float)
    
    for k in range(max_iter):
        r = f - A @ y
        norm_r = get_norm(r, norm_type)
        f_val = func_value(A, f, y)
        
        if verbose:
            print(f"  Итерация {k+1}: y = {np.round(y, 4)}, f(y) = {f_val:.6f}, ||r|| = {norm_r:.2e}")
        
        if np.isnan(norm_r) or np.isinf(norm_r):
            print(f"  [Предупреждение] Расходимость на итерации {k+1}.")
            return y, k, f_val
        
        if norm_r < tol:
            return y, k, f_val
        
        Ar = A @ r
        numerator = np.dot(r, r)
        denominator = np.dot(Ar, r)
        
        if denominator == 0:
            break
            
        alpha = numerator / denominator
        y = y + alpha * r
        
    return y, max_iter, func_value(A, f, y)

def min_residuals(A, f, tol, y0=None, norm_type='2l', max_iter=10000, verbose=False):
    n = len(f)
    y = np.zeros(n) if y0 is None else np.array(y0, dtype=float)
    
    for k in range(max_iter):
        r = f - A @ y
        norm_r = get_norm(r, norm_type)
        f_val = func_value(A, f, y)
        
        if verbose:
            print(f"  Итерация {k+1}: y = {np.round(y, 4)}, f(y) = {f_val:.6f}, ||r|| = {norm_r:.2e}")
        
        if norm_r < tol:
            return y, k, f_val
        
        Ar = A @ r
        numerator = np.dot(r, Ar)
        denominator = np.dot(Ar, Ar)
        
        if denominator == 0:
            break
            
        alpha = numerator / denominator
        y = y + alpha * r
        
    return y, max_iter, func_value(A, f, y)

A = np.array([
    [4, -1, 0, -1, 0, 0],
    [-1, 4, -1, 0, -1, 0],
    [0, -1, 4, 0, 0, -1],
    [-1, 0, 0, 4, -1, 0],
    [0, -1, 0, -1, 4, -1],
    [0, 0, -1, 0, -1, 4]
], dtype=float)

f = np.array([0, 5, 0, 6, -2, 6], dtype=float)

n_values = [2, 3, 4, 5, 10, 12, 15]

print("МЕТОД: Скорейшего спуска")
print("=" * 80)
for n in n_values:
    tol = 10.0**(-n)
    y, iters, f_val = steepest_descent(A, f, tol)
    y_str = ", ".join([f"{v:.5f}" for v in y])
    print(f"n={n:<3} | tol={tol:<10.1e} | итераций={iters:<6} | f(y)={f_val:<15.8f} | y=[{y_str}]")

print("\nМЕТОД: Минимальных невязок")
print("=" * 80)
for n in n_values:
    tol = 10.0**(-n)
    y, iters, f_val = min_residuals(A, f, tol)
    y_str = ", ".join([f"{v:.5f}" for v in y])
    print(f"n={n:<3} | tol={tol:<10.1e} | итераций={iters:<6} | f(y)={f_val:<15.8f} | y=[{y_str}]")

print("\n" + "=" * 80)
print("ДЕМОНСТРАЦИЯ РАЗЛИЧНЫХ НАЧАЛЬНЫХ ПРИБЛИЖЕНИЙ, точность 1e-5:")
print("=" * 80)
starts = {
    "Нулевой": np.zeros(6),
    "Единичный": np.ones(6),
    "Произвольный": np.array([1.0, -2.0, 3.0, -1.0, 2.0, -3.0])
}
for name, y0 in starts.items():
    y, iters, f_val = steepest_descent(A, f, 1e-5, y0=y0)
    print(f"{name:<15} y0={y0} -> итераций={iters:<5}, f(y)={f_val:.8f}, y={np.round(y, 5)}")