from modules.node import node
import math
class open_digraph_circuit:
    def min_id(self):
        ids = self.get_node_ids()
        min = ids[0]
        for id in ids:
            if id < min :
                min = id
        return min

     
    def max_id(self):
        ids = self.get_node_ids()
        if ids == [] :return 0
        max = ids[0]
        for id in ids:
            if id > max :
                max = id
        return max
    
    def shift_indices(self, n):
        shifted_inputs = []
        shifted_outputs = []
        for input_id in self.inputs:
            shifted_inputs.append(input_id + n)
        for output_id in self.outputs:
            shifted_outputs.append(output_id + n)
        for node in self.get_nodes():
            node.set_id(node.get_id() + n)
            new_parents = {}
            for parent_id, multiplicity in node.parents.items():
                new_parents[parent_id + n] = multiplicity
            node.parents = new_parents
            new_children = {}
            for child_id, multiplicity in node.children.items():
                new_children[child_id + n] = multiplicity
            node.children = new_children

        shifted_nodes = {node.get_id(): node for node in self.get_nodes()}
        self.inputs = shifted_inputs
        self.outputs = shifted_outputs
        self.nodes = shifted_nodes


        
 
    def iparallel(self, g):
        g.shift_indices(self.max_id() + 1)
        self.inputs += [n for n in g.inputs]
        self.outputs += [n for n in g.outputs]
        self.nodes.update(g.nodes)

    @classmethod
    def parallel (cls,f,g):
        od = f.copy()
        od.iparallel(g)
        return od

    def icompose(self,f):
        if(len(self.inputs)!=len(f.outputs)):
            raise Exception("different input's number and output's number")
        self.shift_indices(f.max_id + 1)
        l1 = []
        l2 = []
        
        for i in f.outputs:
            n = f.get_node_by_id(i)
            l1.append(f.get_node_by_id(n.get_parent_ids[0]).copy())
        
        for j in self.inputs:
            n = self.get_node_by_id(j)
            l2.append(self.get_node_by_id(n.get_children_ids[0]))
        self.inputs = f.inputs
        L = f.get_nodes()
        
        for n in L:
            if(n.get_id() not in f.outputs and n.get_id() not in [n.get_id() for n in l1]):
                self.nodes[n.get_id()] = n
        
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
        od.icompose(f)
        return od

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
    
    def binaire(self,n,taille=8):
        s = bin(n)[2:]
        od = self.empty()
        for cara in s :
            od.add_node(cara)
        return od

    def porte_copies(self,id1,id2):
        node_1 = self.get_node_by_id(id1)
        node_2 = self.get_node_by_id(id2)
        label = node_2.get_label()
        if node_1.get_label() == '':
            l = node_1.get_children_ids()
            self.remove_nodes_by_id(id1)
            self.remove_nodes_by_id(id2)
            for id in l:
                new_parent = self.add_node(label= label)
                self.add_edge(new_parent, id)

    def porte_non(self, id2, id1):
        node_1 = self.get_node_by_id(id1)
        node_2 = self.get_node_by_id(id2)
        if node_2.get_label() == '~':
            l = node_2.get_children_ids()
            self.add_edge(id1,l[0])
            self.remove_nodes_by_id(id2)
            node_1.set_label(str(int (not int(node_1.get_label()))))

    def porte_ou(self, id1,*args):
        node_ou = self.get_node_by_id(id1)
        l = node_ou.get_children_ids()
        for arg in args:
            node_n = self.get_node_by_id(arg)
            if(node_n.get_label() == '1'):
                self.add_edge(arg,l[0])
                self.remove_nodes_by_id(id1)
                break
            elif(node_n.get_label() == '0'):
                self.remove_nodes_by_id(arg)
                self.porte_element_neutre(id1)

    def porte_element_neutre(self,id1):
        node = self.get_node_by_id(id1)
        if(len(node.get_parent_ids())==0):
            if(node.get_label()=='|' or node.get_label()=='^'):
                node.set_label('0')
            elif(node.get_label()=='&'):
                node.set_label('1')
    
    def porte_ou_exclusif(self,id1,*args):
        nb_porte_non_added = 0
        for arg in args:
            node_n = self.get_node_by_id(arg)
            label=node_n.get_label()
            self.remove_nodes_by_id(arg)
            if(label == '1'):
                nb_porte_non_added+=1
        self.porte_element_neutre(id1)
        if nb_porte_non_added % 2 == 1:
            self.get_node_by_id(id1).set_label('1')


    
    def porte_et(self,id1,*args):
        node_et = self.get_node_by_id(id1)
        l = node_et.get_children_ids()
        for arg in args:
            node_n = self.get_node_by_id(arg)
            if(node_n.get_label() == '0'):
                self.add_edge(arg,l[0])
                self.remove_nodes_by_id(id1)
                break
            elif(node_n.get_label() == '1'):
                self.remove_nodes_by_id(arg)
                self.porte_element_neutre(id1)

    def evaluate(self):
        tri_top = self.tri_top()
        for level in tri_top:
            for id in level:
                if(id in self.get_node_ids()):
                    node = self.get_node_by_id(id)
                    if(node.get_label()==''):
                        self.porte_copies(id,node.get_parent_ids()[0])
                    elif(node.get_label()=='~'):
                        self.porte_non(id,node.get_parent_ids()[0])
                    elif(node.get_label()=='&'):
                        self.porte_et(id,*node.get_parent_ids())
                    elif(node.get_label()=='|'):
                        self.porte_ou(id,*node.get_parent_ids())
                    elif(node.get_label()=='^'):
                        self.porte_ou_exclusif(id,*node.get_parent_ids())
                    
    @classmethod
    def encodeur(cls,n):
        od = cls.empty()
        r=2       
        while 2**r<n+r+1:
            r+=1
        nb_output=r+n
        def is_power_of_two(n):
            if n <= 0:
                return False
            return n & (n-1) == 0
        for i in range(1,n+1):
            od.nodes[i]= node(i,str(i),{},{})
            od.add_input_id(i)
        cpt = 1
        for i in range(1,nb_output+1):
            if is_power_of_two(i):
                od.nodes[i+n]= node(i+n,'^',{},{})
            else:
                od.nodes[i+n]= node(i+n,'',{},{})
                od.add_edge(cpt,i+n)
                cpt+=1
            od.nodes[n+nb_output+i]= node(n+nb_output+i,str(i),{},{})
            od.add_output_id(n+nb_output+i)
            od.add_edge(i+n,n+nb_output+i)
        for i in range(1,nb_output+1):
            if is_power_of_two(i)==False:
                l = list(bin(i)[2:])
                for j in range(len(l)):
                    if int(l[-1-j])==1:
                        od.add_edge(i+n,n+2**j)
        return od 

    @classmethod
    def decodeur(cls,n):
        od = cls.empty()
        r=2
        while 2**r<n+r+1:
            r+=1
        n_input=r+n
        def is_power_of_two(n):
            if n <= 0:
                return False
            return n & (n-1) == 0
        for id in range(1,n_input+1):
            od.nodes[id]= node(id,str(id),{},{})
            od.add_input_id(id)   
            if is_power_of_two(id):
                od.nodes[id+n_input] = node(id+n_input,'^',{},{})
            else:
                od.nodes[id+n_input]=node(id+n_input,'',{},{})
            od.add_edge(id,id+n_input)
        power=1
        for id in range(1,n_input+1):
            if is_power_of_two(id)==False:
                l = list(bin(id)[2:])
                for i in range(len(l)):
                    if int(l[-1-i])==1:
                        od.add_edge(id+n_input,n_input+2**i)          
            else:
                od.nodes[2*n_input+power]=node(2*n_input+power,'',{},{})
                od.add_edge(id+n_input,2*n_input+power)
                power+=1
        nb_node=len(od.nodes)
        indice_output=1
        for i in range(1,n_input+1):
            if is_power_of_two(i)==False:
                nb_node+=1
                od.nodes[nb_node]=node(nb_node,'&',{},{})
                id_node_and=nb_node
                for j in range(r):
                    if (i+n_input in od.get_node_by_id(n_input+2**j).get_parent_ids())==False:
                        nb_node+=1
                        od.nodes[nb_node]=node(nb_node,'~',{},{})
                        od.add_edge(2*n_input+j+1,nb_node)
                        od.add_edge(nb_node,id_node_and)
                    else:
                        od.add_edge(2*n_input+j+1,id_node_and)
                nb_node+=1
                od.nodes[nb_node]=node(nb_node,'^',{},{})
                od.add_edge(id_node_and,nb_node)
                od.add_edge(n_input+i,nb_node)
                nb_node+=1
                od.nodes[nb_node]=node(nb_node,str(indice_output),{},{})
                od.add_output_id(nb_node)
                od.add_edge(nb_node-1,nb_node)
                indice_output+=1
        return od
    
    @classmethod
    def encoder(cls,bin_list):
        length = len(bin_list)
        encodeur = cls.encodeur(length)
        for i, bin in enumerate(bin_list):
            encodeur.get_node_by_id(i+1).set_label(str(bin))
        output_ids = sorted(encodeur.get_output_ids().copy())
        encodeur.evaluate()
        l = []
        for id_output in output_ids:
            id_parent = encodeur.get_node_by_id(id_output).get_parent_ids()[0]
            l.append(int(encodeur.get_node_by_id(id_parent).get_label()))
        return l


    @classmethod
    def decoder(cls,bin_list):
        length = len(bin_list)
        power_2 = math.ceil(math.log2(length))
        n = length - power_2
        decodeur = cls.decodeur(n)
        for i, bin in enumerate(bin_list):
            decodeur.get_node_by_id(i+1).set_label(str(bin))
        output_ids = sorted(decodeur.get_output_ids().copy())
        decodeur.evaluate()
        l = []
        for id_output in output_ids:
            id_parent = decodeur.get_node_by_id(id_output).get_parent_ids()[0]
            l.append(int(decodeur.get_node_by_id(id_parent).get_label()))
        return l
    
    @classmethod
    def one_bit_check(cls,l):
        l1 = cls.encoder(l)
        for i in range(len(l1)):
            l2 = l1.copy()
            l2[i] = 1 - l2[i]
            result = cls.decoder(l2)
            if result != l : return False
        return True
    
    @classmethod
    def two_bits_check(cls,l):
        l1 = cls.encoder(l)
        for i in range(len(l1)-1):
            for j in range(i+1,len(l1)):
                l2 = l1.copy()
                l2[i] = 1 - l2[i]
                l2[j] = 1 - l2[j]
                result = cls.decoder(l2)
                if result != l : return False
        return True
    
    def porte_ou_exclusif_cpt(self,id1,*args):
        nb_porte_non_added = 0
        for arg in args:
            node_n = self.get_node_by_id(arg)
            label=node_n.get_label()
            self.remove_nodes_by_id(arg)
            if(label == '1'):
                nb_porte_non_added+=1
        self.porte_element_neutre(id1)
        if nb_porte_non_added % 2 == 1:
            self.get_node_by_id(id1).set_label('1')
        return nb_porte_non_added
    
    def new_porte_ou_exclusif_cpt(self,id1,*args):
        nb_porte_non_added = 0
        for arg in args:
            node_n = self.get_node_by_id(arg)
            label=node_n.get_label()
            self.remove_nodes_by_id(arg)
            if(label == '1'):
                nb_porte_non_added+=1
        self.porte_element_neutre(id1)
        if nb_porte_non_added % 2 == 1:
            self.get_node_by_id(id1).set_label('1')
        return nb_porte_non_added%2
    
    
    def evaluate_cpt(self):
        cpt=0
        tri_top = self.tri_top()
        for level in tri_top:
            for id in level:
                if(id in self.get_node_ids()):
                    node = self.get_node_by_id(id)
                    if(node.get_label()==''):
                        self.porte_copies(id,node.get_parent_ids()[0])
                    elif(node.get_label()=='~'):
                        self.porte_non(id,node.get_parent_ids()[0])
                    elif(node.get_label()=='&'):
                        self.porte_et(id,*node.get_parent_ids())
                    elif(node.get_label()=='|'):
                        self.porte_ou(id,*node.get_parent_ids())
                    elif(node.get_label()=='^'):
                        cpt+=self.porte_ou_exclusif_cpt(id,*node.get_parent_ids())
                    cpt+=1
        return cpt
    
    def new_evaluate_cpt(self):
        cpt=0
        tri_top = self.tri_top()
        for level in tri_top:
            for id in level:
                if(id in self.get_node_ids()):
                    node = self.get_node_by_id(id)
                    if(node.get_label()==''):
                        self.porte_copies(id,node.get_parent_ids()[0])
                    elif(node.get_label()=='~'):
                        self.porte_non(id,node.get_parent_ids()[0])
                    elif(node.get_label()=='&'):
                        self.porte_et(id,*node.get_parent_ids())
                    elif(node.get_label()=='|'):
                        self.porte_ou(id,*node.get_parent_ids())
                    elif(node.get_label()=='^'):
                        cpt+=self.new_porte_ou_exclusif_cpt(id,*node.get_parent_ids())
                    cpt+=1
        return cpt 
    
    def porte_ou_exclusif_cpt(self,id1,*args):
        nb_porte_non_added = 0
        for arg in args:
            node_n = self.get_node_by_id(arg)
            label=node_n.get_label()
            self.remove_nodes_by_id(arg)
            if(label == '1'):
                nb_porte_non_added+=1
        self.porte_element_neutre(id1)
        if nb_porte_non_added % 2 == 1:
            self.get_node_by_id(id1).set_label('1')
        return nb_porte_non_added
    
    def new_porte_ou_exclusif_cpt(self,id1,*args):
        nb_porte_non_added = 0
        for arg in args:
            node_n = self.get_node_by_id(arg)
            label=node_n.get_label()
            self.remove_nodes_by_id(arg)
            if(label == '1'):
                nb_porte_non_added+=1
        self.porte_element_neutre(id1)
        if nb_porte_non_added % 2 == 1:
            self.get_node_by_id(id1).set_label('1')
        return nb_porte_non_added%2
    
    
    def evaluate_cpt(self):
        cpt=0
        tri_top = self.tri_top()
        for level in tri_top:
            for id in level:
                if(id in self.get_node_ids()):
                    node = self.get_node_by_id(id)
                    if(node.get_label()==''):
                        self.porte_copies(id,node.get_parent_ids()[0])
                    elif(node.get_label()=='~'):
                        self.porte_non(id,node.get_parent_ids()[0])
                    elif(node.get_label()=='&'):
                        self.porte_et(id,*node.get_parent_ids())
                    elif(node.get_label()=='|'):
                        self.porte_ou(id,*node.get_parent_ids())
                    elif(node.get_label()=='^'):
                        cpt+=self.porte_ou_exclusif_cpt(id,*node.get_parent_ids())
                    cpt+=1
        return cpt
    
    def new_evaluate_cpt(self):
        cpt=0
        tri_top = self.tri_top()
        for level in tri_top:
            for id in level:
                if(id in self.get_node_ids()):
                    node = self.get_node_by_id(id)
                    if(node.get_label()==''):
                        self.porte_copies(id,node.get_parent_ids()[0])
                    elif(node.get_label()=='~'):
                        self.porte_non(id,node.get_parent_ids()[0])
                    elif(node.get_label()=='&'):
                        self.porte_et(id,*node.get_parent_ids())
                    elif(node.get_label()=='|'):
                        self.porte_ou(id,*node.get_parent_ids())
                    elif(node.get_label()=='^'):
                        cpt+=self.new_porte_ou_exclusif_cpt(id,*node.get_parent_ids())
                    cpt+=1
        return cpt