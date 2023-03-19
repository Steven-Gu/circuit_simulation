import random

class open_digraph_matrix:
    @classmethod
    def random(n, bound, inputs=0, outputs=0, form="free"):
        '''
        
        '''
        if form=="free":
            A = random_int_matrix(n,bound)
        elif form=="DAG":
            A = random_triangular_int_matrix(n,bound)
        elif form=="oriented":
            A = random_oriented_int_matrix(n,bound)
        elif form=="loop-free":
            A = random_int_matrix(n,bound,True)
        elif form=="undirected":
            A = random_symmetric_int_matrix(n,bound,False)
        elif form=="loop-free undirected":
            A = random_symmetric_int_matrix(n,bound,True)
        else:
            raise ValueError("Invalid form specified")
        od = graph_from_adjacency_matrix(A)
        od.set_input_ids(inputs)
        od.set_output_ids(outputs)
        return od

    def convert_dict(self):
        return {id: i for i, id in enumerate(self.get_node_ids())}

    def adjacency_matrix(self):
        nb_nodes = len(self.nodes)
        node_id_to_index = self.convert_dict()
        adjacency_matrix = [[0 for i in range(nb_nodes)] for j in range(nb_nodes)]
        for node_id in self.nodes.keys():
            node_index = node_id_to_index[node_id]
            node = self.get_node_by_id(node_id)
            for child_id in node.get_children_ids():
                child_index = node_id_to_index[child_id]
                adjacency_matrix[node_index][child_index] = node.children[child_id]
        return adjacency_matrix
    
def random_int_list(n, bound) :
    return [random.randint(0,bound) for i in range(n)]


def random_int_matrix(n, bound, null_diag=True, number_generator=lambda: random.random()):
    return [[round(bound * number_generator()) if (not null_diag or j != i) else 0 for j in range(n)] for i in range(n)]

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


def graph_from_adjacency_matrix(A, labels=None):
    nodes = []
    n_node = len(A)
    for i in range(n_node):
        parents = {}
        children = {}
        for j in range(n_node):
            if A[i][j] > 0:
                children[j] = A[i][j]
            if A[j][i] > 0:
                parents[j] = A[j][i]
        label = '' if labels == None else labels[i]
        nodes.append(node(i, label, parents, children))
    return open_digraph({}, {}, nodes)