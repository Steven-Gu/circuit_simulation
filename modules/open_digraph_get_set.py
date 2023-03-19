class open_digraph_get_set:
   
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
    def get_node_ids(self):
        '''
        return the list of ids of nodes in digraph
        '''
        return self.nodes.keys()

    def get_node_by_id(self,id): 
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