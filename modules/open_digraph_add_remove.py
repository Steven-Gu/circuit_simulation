import random
from modules.node import node
class open_digraph_add_remove:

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
        return the id of the new node
        '''
        id = self.new_id()
        p = dict() if parents == None else parents
        c = dict() if children == None else children
        nnode = node(id,label,p,c)
        ps = self.get_node_by_ids(nnode.get_parent_ids())
        cs = self.get_node_by_ids(nnode.get_children_ids())
        for parent in ps:
            for _ in range(p[parent.get_id()]):
                parent.add_children_id(id)
            if parent.id in self.inputs: self.inputs.remove(parent.id)
        for child in cs:
            for _ in range(c[child.get_id()]):
                child.add_parent_id(id)
            if child.id in self.outputs: self.outputs.remove(child.id)
        self.nodes[id] = nnode
        return id



    def remove_edges(self, *args):
        '''
        remove one edge between the two nodes which ids are given
        '''
        for (src,tgt) in args:
            nsrc = self.get_node_by_id(src)
            ntgt = self.get_node_by_id(tgt)
            nsrc.remove_child_once(tgt)
            ntgt.remove_parent_once(src)
            if src in self.inputs:
                self.inputs.remove(src)
            if tgt in self.outputs:
                self.outputs.remove(tgt)



    def remove_several_parallel_edges(self,*args):
        '''
        remove all edges between the two nodes which ids are given
        '''
        for (src,tgt) in args:
            nsrc = self.get_node_by_id(src)
            ntgt = self.get_node_by_id(tgt)
            nsrc.remove_children_id(tgt)
            ntgt.remove_parent_id(src)
            if src in self.inputs:
                self.inputs.remove(src)
            if tgt in self.outputs:
                self.outputs.remove(tgt)

    def remove_nodes_by_id(self,*args):
        '''
        remove all the node with given ids
        '''
        for id in args:
            if id in self.inputs: self.inputs.remove(id)
            if id in self.outputs: self.outputs.remove(id)
            node = self.nodes.pop(id)
            p_ids = node.get_parent_ids()
            c_ids = node.get_children_ids()
            parents = self.get_node_by_ids(p_ids)
            children = self.get_node_by_ids(c_ids)
            for parent in parents:
                parent.remove_children_id(id)
                if parent.id in self.inputs: self.inputs.remove(parent.id)
            for child in children:
                child.remove_parent_id(id)
                if child.id in self.outputs: self.outputs.remove(child.id)
        
    def __delitem__(self, key):
        self.remove_node_by_id(key)


    def add_input_node(self,id):
        '''
        id: int; the node's id we are pointing at
        add an input node at the node with given id 
        return the id of this input node
        '''
        if id not in self.get_node_ids():
            raise ValueError("id didn't exist")
        else:
            if id in self.inputs: self.inputs.remove(id)
            if id in self.outputs: self.outputs.remove(id)
            n_id =self.new_id()
            noeud = node(n_id,'',dict(),{id:1})
            self.get_node_by_id(id).add_parent_id(n_id)
            self.add_input_id(n_id)
            self.nodes[n_id]=noeud
            return n_id
    
    def add_output_node(self,id):
        '''
        id: int; the node's id we are departing
        add an output node at the node with given id 
        return the id of this output node
        '''
        if id not in self.get_node_ids():
            raise ValueError("id didn't exist")
        else:
            if id in self.inputs: self.inputs.remove(id)
            if id in self.outputs: self.outputs.remove(id)
            n_id =self.new_id()
            noeud = node(n_id,'',{id:1},dict())
            self.get_node_by_id(id).add_children_id(n_id)
            self.add_output_id(n_id)
            self.nodes[n_id]=noeud
            return n_id