import random

def random_symmetric_int_matrix(n, bound, null_diag=True):
    A = []
    for i in range(n):
        A.append([0] * n)
    
    start = int(not null_diag)
    for x in range(n):
        for y in range(x + start, n):
            A[x][y] = random.randint(0, bound)
            A[y][x] = A[x][y]
    
    return A

def random_oriented_int_matrix(n, bound, null_diag=True):
    A = []
    for i in range(n):
        A.append([0] * n)
    
    start = int(not null_diag)
    for x in range(n):
        for y in range(x + start, n):
            k = random.randint(0, bound)
            if random.randint(0, 1) == 0:
                A[x][y] = k
            else:
                A[y][x] = k
    
    return A
    
    
