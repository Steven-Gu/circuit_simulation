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
        return node (self.id, self.label, self.parents, self.children)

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

    def __str__(self):
        '''
        return string form of node
        '''
        s = "id = " + str(self.id) + "\nlabel = " + str(self.label) + "\nparents: "
        for k, v in self.parents.items():
            s += str(k) + " : " + str(v) + " arrêt(s)\b"
        s += "\nchildrens: "
        for k, v in self.children.items():
            s += str(k) + " : " + str(v) + " arrêt(s)\b"
        s += "\n"
        return s

    def __repr__(self):
        '''
        return string form of node
        '''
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
        '''
        id: int; the new output id we are adding
        add an output according to the given id
        '''
        self.outputs.append(id)

    def new_id(self)->int:
        '''
        return a int which doesn't exist in the graph
        '''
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



    def remove_edges(self, *args):
        '''
        remove one edge between the two nodes which ids are given
        '''
        '''
        remove one edge between the two nodes which ids are given
        '''
        for src,tgt in args:
            nsrc = self.get_node_by_id(src)
            ntgt = self.get_node_by_id(tgt)
            nsrc.remove_child_once(tgt)
            ntgt.remove_parent_once(src)

    def remove_several_parallel_edges(self,*args):
        '''
        remove all edges between the two nodes which ids are given
        '''
        '''
        remove all edges between the two nodes which ids are given
        '''
        for src,tgt in args:
            nsrc = self.get_node_by_id(src)
            ntgt = self.get_node_by_id(tgt)
            nsrc.remove_children_id(tgt)
            ntgt.remove_parent_id(src)

    def remove_nodes_by_id(self,*args):
        '''
        remove all the node with given ids
        '''
        '''
        remove all the node with given ids
        '''
        for id in args:
            node = self.nodes.pop(id)
            p_ids = node.get_parent_ids()
            c_ids = node.get_children_ids()
            parents = self.get_node_by_ids(p_ids)
            children = self.get_node_by_ids(c_ids)
            for parent in parents:
                parent.remove_children_id(id)
            for child in children:
                child.remove_parent_id(id)
        
    def __delitem__(self, key):
        self.remove_node_by_id(key)


    def add_input_node(self,id):
        '''
        id: int; the node's id we are pointing at
        add an input node at the node with given id 
        '''
        '''
        id: int; the node's id we are pointing at
        add an input node at the node with given id 
        '''
        if id not in self.get_node_ids():
            raise ValueError("id didn't exist")
        else:
            if id in self.inputs: self.inputs.remove(id)
            if id in self.outputs: self.outputs.remove(id)
            n_id =self.new_id()
            noeud = node(n_id,'',dict(),{id:1})
            self.get_node_by_id(id).add_parent_id(n_id)
            self.inputs.append(n_id)
            self.nodes[n_id]=noeud
    
    def add_output_node(self,id):
        '''
        id: int; the node's id we are departing
        add an output node at the node with given id 
        '''
        '''
        id: int; the node's id we are departing
        add an output node at the node with given id 
        '''
        if id not in self.get_node_ids():
            raise ValueError("id didn't exist")
        else:
            if id in self.inputs: self.inputs.remove(id)
            if id in self.outputs: self.outputs.remove(id)
            n_id =self.new_id()
            noeud = node(n_id,'',{id:1},dict())
            self.get_node_by_id(id).add_children_id(n_id)
            self.outputs.append(n_id)
            self.nodes[n_id]=noeud
        
    def is_well_formed(self):
        '''
        return true if the digraph is well formed, false else
        '''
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
        '''
        return an error if the graph is not well formed
        '''
        if not self.is_well_formed:
            raise Exception("graphe n'est pas bien formé")

    def __str__(self):
        '''
        return string form of digraph
        '''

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
        '''
        return string form of digraph
        '''
        return str(self)
