import random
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
        return self.id

    def get_label(self):
        return self.label

    def get_parent_ids(self):
        return self.parents.keys()

    def get_children_ids(self):
        return self.children.keys()

    def copy(self):
        return node (self.id, self.label, self.parents, self.children)

    def set_id(self,id):
        self.id = id

    def set_label(self,label):
        self.label = label

    def set_parent_ids(self,ids):
        self.parents = ids
    
    def set_children_ids(self,ids):
        self.children = ids

    def add_children_id(self,id):
        if id in self.children:
            self.children[id] = self.children[id] +1
        else:
            self.children[id]=1
    
    def add_parent_id(self,id):
        if id in self.parents:
            self.parents[id] = self.parents[id] +1
        else:
            self.parents[id]=1

    def remove_parent_once(self,id):
        if id in self.parents:
            self.parents[id] -= 1
        if self.parents[id]==0:
            self.parents.pop(id,None)
    
    def remove_child_once(self,id):
        if id in self.children:
            self.children[id] -= 1
        if self.children[id]==0:
            self.children.pop(id,None)

    def remove_parent_id(self,id):
        self.parents.remove(id)

    def remove_children_id(self,id):
        self.children.remove(id)

    def __str__(self):
        s = "id = " + str(self.id) + "\nlabel = " + str(self.label) + "\nparents: "
        for k, v in self.parents.items():
            s += str(k) + " : " + str(v) + " arrêt(s)\b"
        s += "\nchildrens: "
        for k, v in self.children.items():
            s += str(k) + " : " + str(v) + " arrêt(s)\b"
        s += "\n"
        return s

    def __repr__(self):
        return str(self)



class open_digraph: # for open directed graph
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

    def copy(self):
        '''
        copy and return myself
        '''
        return open_digraph(self.inputs, self.outputs, self.nodes.values())

    def get_input_ids(self):
        '''
        return the list of all inputs id
        '''
        return self.inputs

    def get_output_ids(self):
        '''
        return the list of all outputs id
        '''
        return self.outputs

    def get_id_node_map(self):
        '''
        return the dict which value is nodes in digraph and key is their ids
        '''
        return self.nodes

    def get_nodes(self):
        '''
        return the list of nodes in digraph
        '''
        return self.nodes.values()

    def get_node_ids(self):
        '''
        return the list of ids of nodes in digraph
        '''
        return self.nodes.keys()

    def get_node_by_id(self,id:int)->node: 
        '''
        id: int; the node's id we are looking for
        return the node corresponds to the given id 
        raise error when the id is not in the digraph
        '''
        if id in self.nodes:
            return self.nodes[id]
        else:
            raise KeyError("Id n'existe pas!")
    
    def get_node_by_ids(self,ids:list):
        '''
        ids: int list; the list of nodes' ids we are looking for
        return the list of nodes correspond to the given ids 
        raise error when an id is not in the digraph
        '''
        n = []
        for id in ids:
            if id in self.nodes:
                n.append(self.nodes[id])
            else : raise KeyError(f"Id : {id} n'existe pas!")
        return n
    
    def set_input_ids(self,ids):
        '''
        ids: int list; list of input ids
        set the inputs according to the given ids
        '''
        self.inputs = ids

    def set_output_ids(self,ids):
        '''
        ids: int list; list of output ids
        set the outputs according to the given ids
        '''
        self.outputs = ids

    def add_input_id(self,id):
        '''
        id: int; the new input id we are adding
        add an input according to the given id
        '''
        self.inputs.append(id)

    def add_output_id(self,id):
        '''
        id: int; the new output id we are adding
        add an output according to the given id
        '''
        self.outputs.append(id)

    def new_id(self)->int:
        '''
        return a int which doesn't exist in the graph
        '''
        ids = self.get_node_ids()
        i = random.randint(0,1000)
        while i in ids: i = random.randint(0,1000)
        return i
        
    def add_edge(self,src:int,tgt:int):
        '''
        src:int; the source node's id to begin 
        tgt:int; the target node's id to go 
        add an edge between src and tgt
        '''
        srcnode = self.get_node_by_id(src)
        tgtnode = self.get_node_by_id(tgt)
        srcnode.add_children_id(tgt)
        tgtnode.add_parent_id(src)
        if tgt in self.inputs: self.inputs.remove(tgt)
        if src in self.outputs: self.outputs.remove(src)

    def add_edges(self,edges:list):
        '''
        edges: int list; list of ids
        add an edege in every two node in the list
        '''
        for src,tgt in edges:
            self.add_edge(src,tgt)

    def add_node(self,label='', parents=None, children=None):
        '''
        label: string; label of the new node
        parents: int->int dict; maps a parent node's id to its multiplicity
        children: int->int dict; maps a child node's id to its multiplicity
        add a new node to the open_digraph
        '''
        id = self.new_id()
        p = dict() if parents == None else parents
        c = dict() if children == None else children
        nnode = node(id,label,p,c)
        ps = self.get_node_by_ids(nnode.get_parent_ids())
        cs = self.get_node_by_ids(nnode.get_children_ids())
        for parent in ps:
            parent.add_children_id(id)
        for child in cs:
            child.add_parent_id(id)
        self.nodes[id] = nnode

    def __str__(self):
        '''
        return string form of digraph
        '''
        s = "inputs = "
        for i in self.inputs:
            s += str(i) + "\b"
        s += "\noutputs: "
        for o in self.outputs:
            s += str(o) + "\b"
        for id, node in self.nodes.items():
            s += str(node) + "\n"
        return s

    def __repr__(self):
        '''
        return string form of digraph
        '''
        return str(self)