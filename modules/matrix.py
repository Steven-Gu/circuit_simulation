from open_digraph import open_digraph
import random


def random_int_list(n, bound) :
    return [random.randint(0,bound) for i in range(n)]


def random_int_matrix(n, bound, null_diag=True):
    return [[random.randint(0, bound) if (not null_diag or j != i) else 0 for j in range(n)] for i in range(n)]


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

def random_triangular_int_matrix(n, bound, null_diag=True):
    A = []
    start = int(not null_diag)
    for i in range(n):
        Ai = []
        for j in range(n):
            if j < i + start:
                Ai.append(0)
            else:
                Ai.append(random.randint(0, bound))
        A.append(Ai)
    return A


def graph_from_adjacency_matrix(A):
    """
    A:list[list[int]]; A square matrix that represents the connections between nodes in a graph.
    Each entry in the matrix represents a connection between two nodes.
    labels:(list[str], optional); A list of labels for each node in the graph. If not provided,
    the label for each node will be set to an empty string. Defaults to None.
    Creates an open directed graph from an adjacency matrix representation.                              
    """
    od = open_digraph.empty()
    '''for i in len(A) - 1:
        for j in len(A) - 1:
            if A[i][j] != 0:
                children[j] = '''
    return od
