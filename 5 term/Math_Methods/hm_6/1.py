import numpy as np

def f1(x): return x[0]**2 + x[1]**2 - 2*x[0] - 4*x[1] + 5
def grad_f1(x): return np.array([2*x[0] - 2, 2*x[1] - 4])

def f2(x): return 2*x[0]**2 - 2*x[0]*x[1] + x[1]**2 + 2*x[0] - 2*x[1]
def grad_f2(x): return np.array([4*x[0] - 2*x[1] + 2, -2*x[0] + 2*x[1] - 2])

def f3(x): return x[0]**2 + 2*x[1]**2 + x[2]**2 - 2*x[0]*x[1] - x[0] + 2*x[2]
def grad_f3(x): return np.array([2*x[0] - 2*x[1] - 1, 4*x[1] - 2*x[0], 2*x[2] + 2])

def f4(x): return x[0]**2 + x[1]**2 + x[2]**2 - x[0]*x[1] + x[0] - 2*x[2]
def grad_f4(x): return np.array([2*x[0] - x[1] + 1, 2*x[1] - x[0], 2*x[2] - 2])

def f5(x): return x[0]**2 + x[1]**2 - 0.2*x[0]*x[1] - 2.2*x[0] + 2.2*x[1] + 2.2
def grad_f5(x): return np.array([2*x[0] - 0.2*x[1] - 2.2, 2*x[1] - 0.2*x[0] + 2.2])

def f6(x): return 5*x[0]**2 + 4.075*x[1]**2 - 9*x[0]*x[1] + x[0] + 2
def grad_f6(x): return np.array([10*x[0] - 9*x[1] + 1, 8.15*x[1] - 9*x[0]])

def f7(x, k=1.0):
    u = x[0] + 10*x[1]
    v = x[2] - x[3] + 2*k
    w = x[1] - 2*x[2]
    z = x[0] - x[3] + 11*k
    return u**2 + 5*v**2 + w**4 + 100*z**4

def grad_f7(x, k=1.0):
    u = x[0] + 10*x[1]
    v = x[2] - x[3] + 2*k
    w = x[1] - 2*x[2]
    z = x[0] - x[3] + 11*k
    return np.array([
        2*u + 400*z**3,
        20*u + 4*w**3,
        10*v - 8*w**3,
        -10*v - 400*z**3
    ])

def norm_inf(x): return np.max(np.abs(x))
def norm_1(x): return np.sum(np.abs(x))
def norm_2l(x, l=1): return (np.sum(np.abs(x)**(2*l)))**(1/(2*l))

def line_search(func, x, grad, alpha=1.0, c=1e-4, beta=0.5, max_iter=100):
    f_x = func(x)
    grad_norm_sq = np.dot(grad, grad)
    while max_iter > 0:
        x_new = x - alpha * grad
        if func(x_new) <= f_x - c * alpha * grad_norm_sq:
            return alpha
        alpha *= beta
        max_iter -= 1
    return alpha

def steepest_descent(func, grad_func, x0, tol, norm_type='inf', l=1, max_iter=100000):
    x = np.array(x0, dtype=float)
    iterations = 0
    history = []
    
    def compute_norm(vec):
        if norm_type == 'inf': return norm_inf(vec)
        elif norm_type == '1': return norm_1(vec)
        elif norm_type == '2l': return norm_2l(vec, l)
        else: raise ValueError("Unknown norm type")
    
    while iterations < max_iter:
        grad = grad_func(x)
        grad_norm = compute_norm(grad)
        history.append((x.copy(), func(x), iterations))
        if grad_norm < tol:
            break
        alpha = line_search(func, x, grad)
        x = x - alpha * grad
        iterations += 1
    return x, func(x), iterations, history

functions = [
    (f1, grad_f1, 2), (f2, grad_f2, 2), (f3, grad_f3, 3),
    (f4, grad_f4, 3), (f5, grad_f5, 2), (f6, grad_f6, 2), (f7, grad_f7, 4)
]

initial_points = {
    2: [0.0, 0.0],
    3: [0.0, 0.0, 0.0],
    4: [0.0, 0.0, 0.0, 0.0]
}

epsilons = [10**(-n) for n in [2, 3, 4, 5, 10, 12, 15]]

print("Демонстрация работы метода скорейшего спуска:\n")

for i, (func, grad_func, dim) in enumerate(functions, 1):
    print(f"--- Функция {i} ---")
    x0 = initial_points[dim]
    norm_type = 'inf' 
    
    for eps in epsilons:
        if i == 7:
            current_func = lambda x: func(x, k=1.0)
            current_grad = lambda x: grad_func(x, k=1.0)
        else:
            current_func = func
            current_grad = grad_func
            
        x_opt, f_opt, iters, _ = steepest_descent(
            current_func, current_grad, x0, eps, norm_type=norm_type
        )
        
        print(f"  Точность eps = 10^-{int(np.log10(1/eps))}:")
        print(f"    Приближение: {np.round(x_opt, 6)}")
        print(f"    Значение функции: {f_opt:.8f}")
        print(f"    Число итераций: {iters}")
    print()