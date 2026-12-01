import numpy as np
def nfree(m): return (m-1)//2 if m%2 else m//2-1
def kernel_from_x(m, x):
    """x: array of length nfree(m) >= 0, sum <= 1/2 (feasible triangle). Returns palindromic prob kernel."""
    x = np.asarray(x, dtype=float)
    free = np.maximum(x, 0.0)
    if free.sum() > 0.5:
        free = free*(0.5/free.sum())
    mid = 1.0 - 2.0*free.sum()
    if m % 2:
        return np.concatenate([free, [mid], free[::-1]])
    else:
        half = np.concatenate([free, [mid/2.0, mid/2.0], free[::-1]])
        return half
def x_of_kernel(m,p):
    return np.array([p[i] for i in range(nfree(m))])
def triangle_vertices(m):
    n=nfree(m); V=[np.zeros(n)]
    for i in range(n):
        v=np.zeros(n); v[i]=0.5; V.append(v)
    return V
