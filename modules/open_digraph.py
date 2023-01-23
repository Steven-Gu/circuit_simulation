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

    def copy(self):
        return node (self.id, self.label, self.parents, self.children)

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

    def __init__(self):
        self.inputs = []
        self.outputs = []
        self.nodes = dict()

    def copy(self):
        return open_digraph(self.input, self.outputs, self.nodes)

    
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