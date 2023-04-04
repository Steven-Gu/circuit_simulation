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
        return list(self.parents.keys())

    def get_children_ids(self):
        '''
        return a list of ids of children of node 
        '''
        return list(self.children.keys())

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
        if self is None or n is None:
            return False
        return (self.children == n.children) and (self.parents == n.parents) and (self.id == n.id) and (self.label == n.label)

    def __ne__(self,n):
        return not self == n