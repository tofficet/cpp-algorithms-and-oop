def gram_schmidt(vectors, dot_product):
    basis = []
    
    for a in vectors:
        v = a[:]
        
        for b in basis:
            coef = dot_product(v, b) / dot_product(b, b)
            v = [v[i] - coef * b[i] for i in range(len(v))]
            
        basis.append(v)
        
    return basis

def dot_standard(u, v):
    return sum(x * y for x, y in zip(u, v))

def dot_matrix(u, v, A):
    return sum(u[i] * A[i][j] * v[j] for i in range(len(u)) for j in range(len(v)))

a_vectors = [
    [1, 1, 0, 0],
    [1, 0, 1, 0],
    [1, 0, 0, 1],
    [0, 0, 1, 1]
]

A = [
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 3, 0],
    [0, 0, 0, 2]
]

print("1. Обычное скалярное произведение:")
res1 = gram_schmidt(a_vectors, dot_standard)
for v in res1:
    print([round(x, 3) for x in v])

print("\n2. Скалярное произведение через матрицу A:")
res2 = gram_schmidt(a_vectors, lambda u, v: dot_matrix(u, v, A))
for v in res2:
    print([round(x, 3) for x in v])