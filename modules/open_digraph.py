import copy
import random
from modules.node import node
from modules.open_digraph_matrix import open_digraph_matrix
from modules.open_digraph_get_set import open_digraph_get_set
from modules.open_digraph_add_remove import open_digraph_add_remove
from modules.open_digraph_dot_file import open_digraph_dot_file
from modules.open_digraph_circuit import open_digraph_circuit
from modules.open_digraph_path import open_digraph_path

class open_digraph(open_digraph_get_set,open_digraph_add_remove,open_digraph_dot_file,open_digraph_matrix,open_digraph_circuit,open_digraph_path): # for open directed graph
    def __init__(self, inputs:list, outputs:list, nodes):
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
    
    def fusion(self, id_1, id_2):
        node_2 = self.get_node_by_id(id_2)
        self.remove_nodes_by_id(id_2)
        for id, count in node_2.parents.items():
            for _ in range(count):
                self.add_edge(id,id_1)
        for id, count in node_2.children.items():
            for _ in range(count):
                self.add_edge(id_1,id)
            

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
                feuille = None
                for node in g.get_nodes():
                    if node.children == dict():
                        feuille = node
                        break
                if feuille == None : return False
                else: 
                    g.remove_nodes_by_id(feuille.get_id())
                    return bis(g)
        return bis(g)

    def is_well_formed(self):
        '''
        return a bool: True if the circuit is well-formed, False otherwise.
        Check if the circuit is well-formed (acyclic, and each node has appropriate indegree and outdegree).
        '''
        if not self.is_acyclic():
            return False
        for i in self.nodes.keys():
            if i in self.inputs or i in self.outputs:
                continue
            node = self.get_node_by_id(i)
            label = node.get_label()
            if label == '&' or label == '|' or label == '~':
                if node.outdegree() != 1:
                    return False
            if label == '' or label == '~':
                if node.indegree() != 1:
                    return False
            else: return False
        return True
    
    def parse_parentheses(self, *args):
        gs = self.empty()
        var = set()
        for s in args:
            g = self.empty()
            current_node = g.add_node()
            s2 = ''
            isvar = False
            for char in s:
                if char == '(' :
                    if(isvar): var.add(s2)
                    g.get_node_by_id(current_node).set_label(s2)
                    parent = g.add_node()
                    g.add_edge(parent,current_node)
                    current_node = parent
                    s2 = ''
                    isvar = False
                elif char == ')':
                    if(isvar): var.add(s2)
                    g.get_node_by_id(current_node).set_label(s2)
                    children = g.get_node_by_id(current_node).get_children_ids()[0]
                    current_node = children
                    s2 = ''
                    isvar = False
                else:
                    if(char!='&' and char!='|' and char!='~' and char!=''):
                        isvar = True
                    s2 += char
            gs.iparallel(g)
        entree = dict()
        for id, node in gs.get_id_node_map():
            label = node.get_label()
            if(label!='&' and label!='|' and label!='~' and label!=''):
                if label not in entree.keys():
                    entree[label] = [id]
                else:
                    entree[label].append(id)
        for ids in entree.values():
            id = ids[0]
            for i in ids[1:]:
                gs.fusion(id,i)
            gs.get_node_by_id(id).set_label('')
        
        return gs, var
    
    @classmethod
    def bool_circ_random(cls, n, inputs_, outputs_):
        id_inputs = []
        id_outputs = []
        od = cls.random(n,1,0,0,'DAG')
        nodes = od.get_nodes()
        for node in nodes:
            id = node.get_id()
            if node.get_parent_ids() == []:
                id_inputs.append(od.add_input_node(id))
            if node.get_children_ids() == []:
                id_outputs.append(od.add_output_node(id))
            if node.indegree() == 1 and node.outdegree() == 1:
                node.set_label('~')
            elif node.indegree() > 1 and node.outdegree() == 1 :
                if random.randint(0,1) == 0:
                    node.set_label('&')
                else:
                    node.set_label('|')
            elif node.indegree() > 1 and node.outdegree() > 1:
                
                children = node.get_children_ids()
                od.add_node('',{id:1},node.children)
                for child in children:
                    od.remove_several_parallel_edges((id,child))
                
                if random.randint(0,1) == 0:
                    node.set_label('&')
                else:
                    node.set_label('|')
        
        while inputs_ < len(id_inputs):
            id1, id2 = random.sample(id_inputs, 2)
            node1 = od.get_node_by_id(id1).get_children_ids()[0]
            node2 = od.get_node_by_id(id2).get_children_ids()[0]
            od.remove_nodes_by_id(id1,id2)
            id_node = od.add_node('',{},{node1:1,node2:1})
            n_input_id = od.add_input_node(id_node)
            id_inputs.append(n_input_id)
            id_inputs.remove(id1)
            id_inputs.remove(id2)
            
        
        while inputs_ > len(id_inputs):
            id = random.sample(od.get_node_ids(),1)[0]
            while ((id in od.inputs) or (id in od.outputs)):
                id = random.sample(od.get_node_ids(),1)[0]
            n_id = od.add_input_node(id)
            id_inputs.append(n_id)
            
        
        while outputs_ < len(id_outputs):
            id1, id2 = random.sample(id_outputs, 2)
            node1 = od.get_node_by_id(id1).get_parent_ids()[0]
            node2 = od.get_node_by_id(id2).get_parent_ids()[0]
            od.remove_nodes_by_id(id1,id2)
            id_node = od.add_node('',{node1:1,node2:1},{})
            n_output_id = od.add_output_node(id_node)
            id_outputs.append(n_output_id)
            id_outputs.remove(id1)
            id_outputs.remove(id2)
            
        
        while outputs_ > len(id_outputs):
            id = random.sample(od.get_node_ids(),1)[0]
            while ((id in list(od.inputs)) or (id in list(od.outputs))):
                id = random.sample(od.get_node_ids(),1)[0]
            n_id = od.add_output_node(id)
            id_outputs.append(n_id)
        return od
        
    @classmethod
    def adder_0(cls):
        n_0 = node(0,'',{9:1},{2:1,5:1})
        n_1 = node(1,'',{10:1},{2:1,5:1})
        n_2 = node(2,'^',{0:1,1:1},{3:1})
        n_3 = node(3,'',{2:1},{6:1,7:1})
        n_4 = node(4,'',{11:1},{6:1,7:1})
        n_5 = node(5,'&',{0:1,1:1},{8:1})
        n_6 = node(6,'&',{3:1,4:1},{8:1})
        n_7 = node(7,'^',{3:1,4:1},{13:1})
        n_8 = node(8,'|',{5:1,6:1},{12:1})
        i_1 = node(9,'a0',{},{0:1})
        i_2 = node(10,'b0',{},{1:1})
        i_3 = node(11,'cin',{},{4:1})
        o_1 = node(12,'cout',{8:1},{})
        o_2 = node(13,'s0',{7:1},{})
        od = open_digraph([9,10,11],[12,13],[n_0,n_1,n_2,n_3,n_4,n_5,n_6,n_7,n_8,i_1,i_2,i_3,o_1,o_2])
        return od
    
    def Half_Adder(self, n):
        
