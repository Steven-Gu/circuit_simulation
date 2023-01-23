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
        if id in self.children:
            self.parents[id] = self.parents[id] +1
        else:
            self.parents[id]=1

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
        return cls([],[],dict())

    def copy(self):
        return open_digraph(self.inputs, self.outputs, self.nodes.values())

    def get_input_ids(self):
        return self.inputs

    def get_output_ids(self):
        return self.outputs

    def get_id_node_map(self):
        return self.nodes

    def get_nodes(self):
        return self.nodes.values()

    def get_node_ids(self):
        return self.nodes.keys()

    def get_node_by_id(self,id):
        return self.nodes[id]
    
    def get_node_by_ids(self,ids):
        n = []
        for id in ids:
            n.append(self.nodes[id])
        return n
    
    def set_input_ids(self,ids):
        self.inputs = ids

    def set_output_ids(self,ids):
        self.outputs = ids

    def add_input_id(self,id):
        self.inputs.append(id)

    def add_output_id(self,id):
        self.outputs.append(id)

    def new_id(self):
        ids = self.get_node_ids()
        i = 0
        while i in ids: i+=1
        return i
        
    
    def __str__(self):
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
        return str(self)