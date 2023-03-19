import copy
from modules.open_digraph_matrix import open_digraph_matrix
from modules.open_digraph_get_set import open_digraph_get_set
from modules.open_digraph_add_remove import open_digraph_add_remove
from modules.open_digraph_dot_file import open_digraph_dot_file
from modules.open_digraph_circuit import open_digraph_circuit
from modules.open_digraph_path import open_digraph_path

class open_digraph(open_digraph_get_set,open_digraph_add_remove,open_digraph_dot_file,open_digraph_matrix,open_digraph_circuit,open_digraph_path): # for open directed graph
    def __init__(self, inputs, outputs, nodes):
        '''
        inputs: int list; the ids of the input nodes
        outputs: int list; the ids of the output nodes
        nodes: node iter;
        '''
        self.inputs = inputs
        self.outputs = outputs
        self.nodes = {node.id:node for node in nodes} # self.nodes: <int,node> dict

    @classmethod
    def empty(cls):
        '''
        To create an empty graph
        '''
        return cls([],[],dict())

    @classmethod
    def identity(cls, n):
        od = cls.empty()
        for i in range(n): od.add_node()
        od.set_input_ids(od.get_node_ids())
        for id in od.get_node_ids():
            od.add_output_node(id)
        return od

    def copy(self):
        '''
        copy and return myself
        '''
        return open_digraph(self.inputs, self.outputs, copy.deepcopy(list(self.nodes.values())))

         
    def is_well_formed(self):
        '''
        return true if the digraph is well formed, false else
        '''

        for id in self.inputs:
            if id not in self.nodes.keys():
                return False
        for id in self.outputs:
            if id not in self.nodes.keys():
                return False
        for id in self.inputs:
            if (len(self.nodes[id].get_parent_ids()) != 0):
                return False
            else:
                children = self.nodes[id].get_children_ids()
                if len(children) != 1: return False
                for child in children:
                    if self.get_node_by_id(id).children[child] != 1 : return False
        for id in self.outputs:
            if (len(self.nodes[id].get_children_ids()) != 0):
                return False
            else:
                parents = self.nodes[id].get_parent_ids()
                if len(parents) != 1: return False
                for parent in parents:
                    if self.get_node_by_id(id).parents[parent] != 1 : return False
        for id in self.nodes.keys():
            if self.nodes[id].get_id() != id:
                return False
        for id in self.nodes.keys():
            for i in self.nodes[id].get_parent_ids():
                if self.nodes[i].children[id] != self.nodes[id].parents[i]:
                    return False
        return True

    def assert_is_well_formed(self):
        '''
        return an error if the graph is not well formed
        '''
        
        if not self.is_well_formed():
            raise Exception("graphe n'est pas bien formé")

    def __str__(self):
        '''
        return string form of digraph
        '''

        s = "inputs = "
        for i in self.inputs:
            s += str(i) + " "
        s += "\noutputs: "
        for o in self.outputs:
            s += str(o) + " "
        s += "\nnodes:\n"
        for node in self.nodes.values():
            s += str(node) + "\n"
        return s

    def __repr__(self):
        '''
        return string form of digraph
        '''
        return str(self)

    def __eq__(self,od):
        b = (self.inputs == od.inputs and self.outputs == od.outputs)
        if not b : return False
        if self.nodes.keys() != od.nodes.keys(): return False
        else:
            for id in self.nodes.keys():
                if(self.get_node_by_id(id) != od.get_node_by_id(id)):
                    return False
        return True

    def __ne__(self,od):
        return not self==od
            

class bool_circ(open_digraph):
    def init(self, inputs, outputs, nodes):
        '''
        inputs: list of int; ids of input nodes
        outputs: list of int; ids of output nodes
        nodes: list of node; list of nodes in the circuit
        Raises ValueError: If the graph is not well-formed (e.g. contains cycles).
        '''
        super().init(inputs, outputs, nodes)
        if not self.is_well_formed(self):
            raise ValueError("Not a circuit!")

    def is_acyclic(self):
        '''
        return a bool: True if the circuit is acyclic, False otherwise.
        Check if the circuit is acyclic.
        '''
        g = self.copy()
        def bis(g):
            if g.get_nodes() == []:
                return True
            else:
                feuille = 0
                for node in g.get_nodes():
                    if node.children() == dict():
                        feuille = node
                        break
                if feuille == 0 : return False
                else: return g.bis(g.remove_nodes_by_id(feuille.get_id()))
        return bis(g)

    def is_well_formed(self):
        '''
        return a bool: True if the circuit is well-formed, False otherwise.
        Check if the circuit is well-formed (acyclic, and each node has appropriate indegree and outdegree).
        '''
        if not self.is_acyclic():
            return False
        for i in self.nodes.keys():
            node = self.get_node_by_id(i)
            label = node.get_label()
            if label == '&' or label == '|' or label == '~':
                if node.outdegree() != 1:
                    return False
            if label == '' or label == '~':
                if node.indegree() != 1:
                    return False
        return True