class open_digraph_circuit:
    def min_id(self):
        ids = self.nodes.keys()
        min = ids[0]
        for id in ids:
            if id < min :
                min = id
        return min

     
    def max_id(self):
        ids = self.nodes.keys()
        max = ids[0]
        for id in ids:
            if id > max :
                max = id
        return max
    
    def shift_indices(self,n):
        for id in self.inputs:
            id += n
        for id in self.outputs:
            id += n
        for node in self.get_nodes():
            node.set_id(node.get_id() + n)
        self.nodes = {node.id:node for node in self.get_nodes()}
        

    

    
    def iparallel (self,g):
        self.shift_indices(g.max_id+1)
        self.inputs += g.inputs
        self.outputs += g.outputs
        self.nodes = self.nodes.update(g.nodes)

    @classmethod
    def parallel (cls,f,g):
        od = f.copy()
        return od.iparallel(g)

    def icompose(self,f):
        if(len(self.inputs)!=len(f.outputs)):
            raise Exception("different input's number and output's number")
        self.shift_indices(f.max_id + 1)
        l1 = []
        l2 = []
        #get all outputs' parents in f
        for i in f.outputs:
            n = f.get_node_by_id(i)
            l1.append(f.get_node_by_id(n.get_parent_ids[0]).copy())
        #get all inputs' children in f
        for j in self.inputs:
            n = self.get_node_by_id(j)
            l2.append(self.get_node_by_id(n.get_children_ids[0]))
        self.inputs = f.inputs
        L = f.get_nodes()
        #add nodes into dict self.nodes
        for n in L:
            if(n.get_id() not in f.outputs and n.get_id() not in [n.get_id() for n in l1]):
                self.nodes[n.get_id()] = n
        #link input's child and output's parent of two graph
        for k in range(len(l1)):
            l1[k].children[l2[k].get_id()] = 1
            self.nodes[l1[k].get_id()] = l1[k]
            l2[k].parents[l1[k].get_id()] = 1

    @classmethod
    def compose(cls,f,g):
        '''
        f -> g
        '''
        od = g.copy()
        return od.icompose(f)

    def list_connected_components(self):
        components = []
        visited = set()
        for node in self.get_nodes() :
            if node not in visited:
                nodes = []
                stack = [node]
                while stack :
                    current_node = stack.pop()
                    if current_node not in visited:
                        visited.add(current_node)
                        nodes.append(current_node)

                        stack.extend(parent for parent in current_node.parents if parent not in visited)
                        stack.extend(child for child in current_node.children if child not in visited)

                component = self.__class__([],[],nodes)
                components.append(component)
        return components

    def connected_components(self):
        L = self.list_connected_components()
        D = {}
        for id,node in self.nodes.items():
            k = 0
            for digraph in L:
                if node in list(digraph.nodes.values()):
                    D[id] = k
                    break
                k += 1
        return (len(L),D)