import copy
from modules.matrix import open_digraph_matrix
from modules.open_digraph_get_set import open_digraph_get_set
from modules.open_digraph_add_remove import open_digraph_add_remove
from modules.open_digraph_dot_file import open_digraph_dot_file
from modules.open_digraph_circuit import open_digraph_circuit
from modules.open_digraph_path import open_digraph_path
class node:
    def __init__(self, identity, label, parents, children):
        '''
        identity: int; its unique id in the graph
        label: string;
        parents: int->int dict; maps a parent node's id to its multiplicity
        children: int->int dict; maps a child node's id to its multiplicity
        '''
        self.id = identity
        self.label = label
        self.parents = parents
        self.children = children
    def get_id(self):
        '''
        return identity of node
        '''
        return self.id

    def get_label(self):
        '''
        return label of node
        '''
        return self.label

    def get_parent_ids(self):
        '''
        return a list of ids of parents of node 
        '''
        return self.parents.keys()

    def get_children_ids(self):
        '''
        return a list of ids of children of node 
        '''
        return self.children.keys()

    def copy(self):
        '''
        return a node with same id,label,parents and children
        '''
        return node (self.id, self.label, self.parents.copy(), self.children.copy())

    def set_id(self,id):
        '''
        id: int; a new identity
        change the id of node
        '''
        self.id = id

    def set_label(self,label):
        '''
        label: string; a new label
        change the label of node
        '''
        self.label = label

    def set_parent_ids(self,ids):
        '''
        ids: int->int dict; a new dictionary of parent
        change the parents of node
        '''
        self.parents = ids
    
    def set_children_ids(self,ids):
        '''
        ids: int->int dict; a new dictionary of children
        change the children of node
        '''
        self.children = ids

    def add_children_id(self,id):
        '''
        id: int; a new id of children
        If the node is already a child then multiplicity plus one,
        otherwise let it be a new child
        '''
        if id in self.children:
            self.children[id] = self.children[id] +1
        else:
            self.children[id]=1
    
    def add_parent_id(self,id):
        '''
        id: int; id of a new parent
        If the node is already a parent then multiplicity plus one,
        otherwise let it be a new parent
        '''
        if id in self.parents:
            self.parents[id] = self.parents[id] +1
        else:
            self.parents[id]=1

    def remove_parent_once(self,id):
        '''
        id: int; id of a parent
        If there are many ways to go to this parent then multiplicity minus one, 
        otherwise remove this parent
        '''
        if id in self.parents:
            self.parents[id] -= 1
        if self.parents[id]==0:
            self.parents.pop(id,None)
    
    def remove_child_once(self,id):
        '''
        id: int; id of a child
        If there are many ways to go to this child then multiplicity minus one, 
        otherwise remove this child
        '''
        if id in self.children:
            self.children[id] -= 1
        if self.children[id]==0:
            self.children.pop(id,None)

    def remove_parent_id(self,id):
        '''
        id: int; id of a parent
        Remove all routes to this parent
        '''
        self.parents.pop(id,None)

    def remove_children_id(self,id):
        '''
        id: int; id of a child
        Remove all routes to this child
        '''
        self.children.pop(id,None)

    def indegree(self):
        n = 0
        for e in self.parents.values():
            n += e
        return n
    
    def outdegree(self):
        n = 0
        for e in self.children.values():
            n += e
        return n

    def degree(self):
        return self.indegree() + self.outdegree()

    def __str__(self):
        '''
        return string form of node
        '''
        s = "id = " + str(self.id) + "\nlabel = " + str(self.label) + "\nparents: "
        for k, v in self.parents.items():
            s += str(k) + " : " + str(v) + " arrêt(s).   "
        s += "\nchildrens: "
        for k, v in self.children.items():
            s += str(k) + " : " + str(v) + " arrêt(s).   "
        s += "\n"
        return s

    def __repr__(self):
        '''
        return string form of node
        '''
        return str(self)

    def __eq__(self,n):
        return (self.children == n.children) and (self.parents == n.parents) and (self.id == n.id) and (self.label == n.label)

    def __ne__(self,n):
        return not self == n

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