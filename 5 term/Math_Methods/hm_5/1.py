import numpy as np
import time

def generate_spd_matrix(n):
    B = np.random.randn(n, n).astype(np.float32)
    A = B.T @ B + n * np.eye(n, dtype=np.float32)
    return A

def calculate_norms(vectors, A, l_param=2):
    norm_inf = np.max(np.abs(vectors), axis=1)
    norm_l1  = np.sum(np.abs(vectors), axis=1)
    power    = 2 * l_param
    norm_l2l = np.sum(np.abs(vectors)**power, axis=1)**(1.0/power)
    Ax       = vectors @ A
    norm_A   = np.sqrt(np.sum(vectors * Ax, axis=1))
    return {
        "||X||_inf": norm_inf,
        "||X||_1":   norm_l1,
        f"||X||_{2*l_param}": norm_l2l,
        "||X||_A":   norm_A,
    }

def prepare_unit_vectors(vectors, metric='euclidean', A=None, lambda_diag=None):
    if metric == 'euclidean':
        u = vectors
    elif metric == 'lambda':
        u = vectors * np.sqrt(lambda_diag).astype(np.float32)
    elif metric == 'A':
        L = np.linalg.cholesky(A.astype(np.float64)).astype(np.float32)
        u = vectors @ L
    else:
        raise ValueError(metric)

    norms = np.linalg.norm(u, axis=1, keepdims=True).astype(np.float32)
    np.maximum(norms, 1e-30, out=norms)
    u = u / norms
    return u

def count_pairs_by_angle(u, vectors, target_angles=(np.pi/2, np.pi/4, np.pi/3, np.pi/6),
                         tolerance=1e-3, batch_size=64, max_samples=3):
    N = u.shape[0]
    target_cosines = np.cos(np.asarray(target_angles, dtype=np.float32))
    tol = np.float32(tolerance)
    k = len(target_cosines)
    counts  = np.zeros(k, dtype=np.int64)
    samples = [[] for _ in range(k)]

    u_T = np.ascontiguousarray(u.T)
    t0  = time.time()

    for i in range(0, N, batch_size):
        end_i = min(i + batch_size, N)
        cos_block = u[i:end_i] @ u_T
        np.clip(cos_block, -1.0, 1.0, out=cos_block)

        for j in range(k):
            tc = target_cosines[j]
            mask = np.abs(cos_block - tc) < tol
            counts[j] += int(np.count_nonzero(mask))

            if len(samples[j]) < max_samples:
                rows, cols = np.where(mask)
                for r, c in zip(rows, cols):
                    gi = i + int(r)
                    gc = int(c)
                    if gi != gc:
                        samples[j].append((gi, gc, float(cos_block[r, c])))
                        if len(samples[j]) >= max_samples:
                            break

        if (i // batch_size) % 2000 == 0:
            el = time.time() - t0
            print(f"    {end_i}/{N} ({100*end_i/N:.1f}%), {el:.1f}s")

    counts //= 2
    print(f"  Готово за {time.time()-t0:.1f} с")
    return counts, samples

def vec_to_str(v):
    return "[" + ", ".join(f"{x:+.4f}" for x in v) + "]"

def main():
    N = 10**6
    n = 3

    np.set_printoptions(precision=4, suppress=True, linewidth=200)

    print(f"Генерация {N} векторов размерности {n} (float32)...")
    vectors = np.random.randn(N, n).astype(np.float32)

    A = generate_spd_matrix(n)
    lambda_diag = (np.random.rand(n) + 0.5).astype(np.float32)

    print("\n--- Задание 1: Нормы ---")
    norms = calculate_norms(vectors, A, l_param=2)
    print(f"{'Тип нормы':<15} | {'Мин.':<12} | {'Индекс':<10} | {'Макс.':<12} | {'Индекс':<10}")
    print("-" * 70)
    for name, v in norms.items():
        i_min = int(np.argmin(v)); i_max = int(np.argmax(v))
        print(f"{name:<15} | {v[i_min]:<12.4f} | {i_min:<10} | {v[i_max]:<12.4f} | {i_max:<10}")

    print("\n  Самые короткие и самые длинные векторы:")
    for name, v in norms.items():
        i_min = int(np.argmin(v)); i_max = int(np.argmax(v))
        print(f"  [{name}]")
        print(f"    min {i_min}: {vec_to_str(vectors[i_min])}  (норма = {v[i_min]:.4f})")
        print(f"    max {i_max}: {vec_to_str(vectors[i_max])}  (норма = {v[i_max]:.4f})")

    print("\n--- Задание 2: Пары с заданными углами ---")
    angles_rad = [np.pi/2, np.pi/4, np.pi/3, np.pi/6]
    tol = 1e-3

    for label, kwargs in [
        ("[a] Евклидова метрика", dict(metric='euclidean')),
        ("[b] Лямбда-метрика",    dict(metric='lambda', lambda_diag=lambda_diag)),
        ("[c] A-метрика",         dict(metric='A', A=A)),
    ]:
        print(f"\n{label}:")
        u = prepare_unit_vectors(vectors, **kwargs)
        counts, samples = count_pairs_by_angle(u, vectors, angles_rad, tolerance=tol)

        for idx, ang in enumerate(angles_rad):
            cos_target = np.cos(ang)
            print(f"\n  Угол {ang:.4f} рад (cos = {cos_target:.4f}): найдено {counts[idx]:,} пар")
            for (i, j, cos_val) in samples[idx]:
                print(f"    Пара {i} и {j},  cos(θ) = {cos_val:.6f}")
                print(f"      X[{i}] = {vec_to_str(vectors[i])}")
                print(f"      X[{j}] = {vec_to_str(vectors[j])}")
        del u

if __name__ == "__main__":
    main()