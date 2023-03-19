import graphviz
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