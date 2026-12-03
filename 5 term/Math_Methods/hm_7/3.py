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
    elif norm_type == '4l':
        return norm_2l(x, l=2)
    else:
        raise ValueError("Неизвестный тип нормы")

def min_residuals(A, b, tol, norm_type='2l', max_iter=10000, verbose=False):
    n = len(b)
    x = np.zeros(n)
    
    for k in range(max_iter):
        r = b - A @ x
        norm_r = get_norm(r, norm_type)
        
        if verbose:
            print(f"  Итерация {k+1}: x = {np.round(x, 4)}, ||r|| = {norm_r:.2e}")
            
        if norm_r < tol:
            return x, k
        
        Ar = A @ r
        numerator = np.dot(r, Ar)
        denominator = np.dot(Ar, Ar)
        
        if denominator == 0:
            break
            
        alpha = numerator / denominator
        x = x + alpha * r
        
    return x, max_iter

def steepest_descent(A, b, tol, norm_type='2l', max_iter=10000, verbose=False):
    n = len(b)
    x = np.zeros(n)
    prev_norm = float('inf')
    
    for k in range(max_iter):
        r = b - A @ x
        norm_r = get_norm(r, norm_type)
        
        if verbose:
            print(f"  Итерация {k+1}: x = {np.round(x, 4)}, ||r|| = {norm_r:.2e}")

        if np.isnan(norm_r) or np.isinf(norm_r):
            print(f"  [Предупреждение] Расходимость на итерации {k+1}. Метод неприменим.")
            return x, k
        
        if norm_r > 1e10:
            print(f"  [Предупреждение] Норма невязки превысила 1e10 на итерации {k+1}. Расходимость.")
            return x, k
        
        if norm_r < tol:
            return x, k
        
        if norm_r > prev_norm * 1.5 and k > 5:
            print(f"  [Предупреждение] Невязка растёт на итерации {k+1}. Расходимость.")
            return x, k
        
        prev_norm = norm_r
        
        Ar = A @ r
        numerator = np.dot(r, r)
        denominator = np.dot(Ar, r)
        
        if denominator == 0:
            break
            
        alpha = numerator / denominator
        x = x + alpha * r
        
    return x, max_iter

systems = {
    1: {
        "A": np.array([
            [2, 2, -1, 1],
            [4, 3, -1, 2],
            [8, 5, -3, 4],
            [3, 3, -2, 2]
        ], dtype=float),
        "b": np.array([4, 6, 12, 6], dtype=float)
    },
    2: {
        "A": np.array([
            [4, 1, -1, 1],
            [1, 4, -1, -1],
            [-1, -1, 5, 0],
            [1, -1, 0, 3]
        ], dtype=float),
        "b": np.array([-2, -1, 0, 1], dtype=float)
    },
    3: {
        "A": np.array([
            [2.8, 2.1, -1.3, 0.3],
            [-1.4, 4.5, -7.7, 1.3],
            [0.6, 2.1, -5.8, 2.4],
            [3.5, -6.5, 3.2, -7.9]
        ], dtype=float),
        "b": np.array([1, 1, 1, 1], dtype=float)
    },
    4: {
        "A": np.array([
            [4, 1, 1, 0],
            [1, 3, 1, 0],
            [1, 1, 5, -1],
            [0, 0, -1, 4]
        ], dtype=float),
        "b": np.array([6, 6, 6, 6], dtype=float)
    },
    5: {
        "A": np.array([
            [4, -1, 0, -1, 0, 0],
            [-1, 4, -1, 0, -1, 0],
            [0, -1, 4, 0, 0, -1],
            [-1, 0, 0, 4, -1, 0],
            [0, -1, 0, -1, 4, -1],
            [0, 0, -1, 0, -1, 4]
        ], dtype=float),
        "b": np.array([0, 5, 0, 6, -2, 6], dtype=float)
    },
    6: {
        "A": np.array([
            [4, -1, 0, 0, 0, 0],
            [-1, 4, -1, 0, 0, 0],
            [0, -1, 4, 0, 0, 0],
            [0, 0, 0, 4, -1, 0],
            [0, 0, 0, -1, 4, -1],
            [0, 0, 0, 0, -1, 4]
        ], dtype=float),
        "b": np.array([0, 5, 0, 6, -2, 6], dtype=float)
    }
}

def run_experiments():
    n_values = [2, 3, 4, 5, 10, 12, 15]
    

    method_name = "Минимальных невязок"
    solver = min_residuals
    
    # method_name = "Скорейшего спуска"
    # solver = steepest_descent
    
    print(f"МЕТОД: {method_name}")
    print("=" * 80)
    
    for sys_num, data in systems.items():
        A = data["A"]
        b = data["b"]
        
        print(f"\nСИСТЕМА {sys_num} (Размерность: {A.shape[0]}x{A.shape[1]})")
        print("-" * 80)
        print(f"{'n':<4} | {'Точность':<12} | {'Итераций':<10} | {'Решение (x1, x2, ...)'}")
        print("-" * 80)
        
        for n in n_values:
            tol = 10.0**(-n)
            x, iters = solver(A, b, tol, norm_type='2l', verbose=False)
            
            x_str = ", ".join([f"{val:.5f}" for val in x])
            if len(x_str) > 40:
                x_str = x_str[:37] + "..."
            print(f"{n:<4} | {tol:<12.1e} | {iters:<10} | [{x_str}]")
            
        try:
            x_exact = np.linalg.solve(A, b)
            print(f"\n  * Точное решение (проверка): {np.round(x_exact, 5)}")
        except np.linalg.LinAlgError:
            print("\n  * Матрица вырождена, точное решение не найдено.")
        print("-" * 80)

if __name__ == "__main__":
    run_experiments()