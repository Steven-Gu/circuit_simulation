import random
import graphviz
import re
import copy
from modules.matrix import *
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
        parents_copy = copy.deepcopy(self.parents)
        children_copy = copy.deepcopy(self.children)
        return node(self.id, self.label, parents_copy, children_copy)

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
        new_nodes = []
        for node in list(self.nodes.values()):
            new_node = node.copy()
            new_nodes.append(new_node)
        return open_digraph(self.inputs, self.outputs, new_nodes)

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
        

    @classmethod
    def random(n, bound, inputs=0, outputs=0, form="free"):
        '''
        
        '''
        if form=="free":
            A = random_int_matrix(n,bound)
        elif form=="DAG":
            A = random_triangular_int_matrix(n,bound)
        elif form=="oriented":
            A = random_oriented_int_matrix(n,bound)
        elif form=="loop-free":
            A = random_int_matrix(n,bound,True)
        elif form=="undirected":
            A = random_symmetric_int_matrix(n,bound,False)
        elif form=="loop-free undirected":
            A = random_symmetric_int_matrix(n,bound,True)
        else:
            raise ValueError("Invalid form specified")
        od = graph_from_adjacency_matrix(A)
        od.set_input_ids(inputs)
        od.set_output_ids(outputs)
        return od

    def convert_dict(self):
        return {id: i for i, id in enumerate(self.get_node_ids())}

    def adjacency_matrix(self):
        nb_nodes = len(self.nodes)
        node_id_to_index = self.convert_dict()
        adjacency_matrix = [[0 for i in range(nb_nodes)] for j in range(nb_nodes)]
        for node_id in self.nodes.keys():
            node_index = node_id_to_index[node_id]
            node = self.get_node_by_id(node_id)
            for child_id in node.get_children_ids():
                child_index = node_id_to_index[child_id]
                adjacency_matrix[node_index][child_index] = node.children[child_id]
        return adjacency_matrix


    def save_as_dot_file(self, path, verbose=False):
        g = graphviz.Digraph()
        for node_id in self.inputs:
            g.node(str(node_id), label='input')
        for node_id in self.outputs:
            g.node(str(node_id), label='output')
            
        for node in self.get_nodes():
            node_label = f'{node.label} ({node.id})' if verbose else node.label
            g.node(str(node.id), label=node_label)
            for (k,v) in node.children.items():
                while(v!=0):
                    v = v-1
                    g.edge(str(node.get_id()),str(k))
        g.render(directory=path)

    @classmethod
    def from_dot_file(cls, path):
        with open(path, 'r') as dot_file:
            dot_contents = dot_file.read()

        parser = graphviz.parser.Parser()
        parser.parse(dot_contents)

        nodes = {}
        input_nodes = {}
        output_nodes = {}

        # create all the nodes
        for node_id, node_attrs in parser.node_attrs.items():
            if 'label' in node_attrs:
                label = node_attrs['label']
                new_node = node(node_id, label)
                nodes[node_id] = new_node
                if label == 'input':
                    input_nodes[node_id] = new_node
                elif label == 'output':
                    output_nodes[node_id] = new_node

        # add edges to the nodes
        for parent_id, child_ids in parser.edges.items():
            for child_id in child_ids:
                nodes[child_id].add_parent(parent_id)
                nodes[parent_id].add_child(child_id)

        # create the OpenDigraph object
        open_digraph = cls.empty()
        open_digraph.nodes = nodes
        open_digraph.input_nodes = input_nodes
        open_digraph.output_nodes = output_nodes

        return open_digraph
    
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

                component = open_digraph([],[],nodes)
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
    

    def dijkstra(self, src, tgt=None, direction=None):
        def min(l, dist):
            u = l[0]
            for v in l:
                if dist[v] < dist[u]:
                    u = v
            return u
        Q = [src]
        dist = {src:0}
        prev = dict()
        while Q :
            u = min(Q,dist)
            Q.remove(u)
            if u == tgt:
                break
            if direction == -1:
                neighbours = self.get_node_by_ids(u.get_parent_ids())
            elif direction == 1:
                neighbours = self.get_node_by_ids(u.get_children_ids())
            else:
                neighbours = self.get_node_by_ids(u.get_parent_ids()).extend(self.get_node_by_ids(u.get_children_ids()))
            for v in neighbours:
                if v not in dist.keys():
                    Q.append(v)
                if v not in dist.keys() or dist[v] > dist[u] + 1:
                    dist[v] = dist[u] + 1
                    prev[v] = u
        return dist,prev
    
    def shortest_path(self, u, v, direction=None):
        dist, prev = self.dijkstra(u, tgt=v, direction=direction)
        if v not in dist:
            return None
        path = [v]
        tmp = v
        while tmp != u:
            tmp = prev[tmp]
            path.append(tmp)
        path.reverse()
        return dist[v], path
    

    def ancestor_common_distance(self,a,b):
        dist_a, prev_a = self.dijkstra(a,direction=-1)
        dist_b, prev_b = self.dijkstra(b,direction=-1)
        dist=dict()
        for node in prev_a.keys():
            if node in prev_b.keys():
                dist[node] = (dist_a[node],dist_b[node])
        return dist
    

    def tri_top(self):
        tri = []
        current_graph = self.copy()
        while current_graph.nodes :
            l = []
            for id in list(current_graph.nodes.keys()) :
                if current_graph.get_node_by_id(id).parents == {} :
                    l.append(id)
            if l==[]:
                raise ValueError("est cyclique!")
            current_graph.remove_nodes_by_id(*l)
            tri.append(l)

        return tri
    
    def n_Prof(self,id):
        tri = self.tri_top()
        k = 0
        for l in tri:
            if id in l:
                return k
            else: k += 1

    def prof(self):
        l = self.tri_top()
        return len(l) - 1

    def max_path(self, u, v):
        tri = self.tri_top()
        k = self.n_Prof(u)
        dist = {}
        dist[u] = 0
        prev = {}
        prev[u] = [u]
        while ((v not in dist.keys())and(k < len(tri)-1)):
            k += 1
            for id in tri[k]:
                node = self.get_node_by_id(id)
                # check if it has a parent in dist
                for i in node.get_parent_ids():
                    if i in dist.keys():
                        dist[id] = dist[i] + 1
                        prev[id] = prev[i] + [id]
        if v in dist.keys():
            return (prev[v], dist[v])
        else:
            return None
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
    def __init__(self, inputs, outputs, nodes):
        super().__init__(inputs, outputs, nodes)
        if not self.is_well_formed(self):
            raise ValueError("Not a circuit!")

    def is_acyclic(self):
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
