import graphviz
import re
import os
from modules.node import node
class open_digraph_dot_file:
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
        nodes = dict()
        with open(path, 'r') as f:
            dot = f.read() 
            node_pattern = re.compile(r'\s*(\d+)\s+\[label="(\w+)')
            edge_pattern = re.compile(r'\s*(\d+)\s+->\s+(\d+)')
            for line in dot.split('\n'):
                match = node_pattern.match(line)
                if match:
                    id, label = match.groups()
                    if int(id) not in nodes.keys():
                        nodes[int(id)]=(node(int(id), label,{},{}))
                    else:
                        nodes[int(id)].set_label(label)
                else:
                    match = edge_pattern.match(line)
                    if match:
                        source, target = match.groups()
                        source_id = int(source)
                        target_id = int(target)
                        nodes[source_id].add_children_id(target_id)
                        if target_id not in nodes.keys():
                            nodes[target_id] = node(target_id,'',{},{})
                        nodes[target_id].add_parent_id(source_id)
        return cls([],[],nodes.values())
    
    def display(self):
        self.save_as_dot_file('/dots',True)
        #version Linux
        #os.system('envice /dots/Digraph.gv.pdf')
        #version Mac
        os.system('open -a Preview \dots/Digraph.gv.pdf')