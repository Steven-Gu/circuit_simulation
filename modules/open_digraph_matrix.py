from modules.matrix import *
from modules.node import node
class open_digraph_matrix:
    @classmethod
    def graph_from_adjacency_matrix(cls, A, labels=None):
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
        return cls([], [], nodes)

    @classmethod
    def random(cls, n, bound, inputs=0, outputs=0, form="free"):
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
        od = cls.graph_from_adjacency_matrix(A)
        ids = od.get_node_ids()
        for i in range(inputs):
            od.add_input_node(ids[i])
        for i in range(outputs):
            od.add_output_node(ids[i])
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