class open_digraph_path:
    def dijkstra(self, src, tgt=None, direction=None):
        '''
        src: int; id of the source node.
        tgt: Optional[int]; id of the target node. If None, returns distances to all nodes.
        direction: Optional[int]; The direction of edges to follow (1 for forward, -1 for backward, default is None for both).
        return a tuple of two dictionaries: 
              - dist: A dictionary where the key-value pairs represent node ids and their shortest distances from src.
              - prev: A dictionary where the key-value pairs represent node ids and their previous nodes in the shortest paths from src.
        Computes the shortest distance from node src to node tgt or all nodes if tgt is None
        in the direction specified by direction. If direction is None, it considers both directions.
        '''
        def get_min(l, dist):
            u = l[0]
            for v in l:
                if dist[v] < dist[u]:
                    u = v
            return u
        Q = [src]
        dist = {src:0}
        prev = dict()
        while Q :
            u = get_min(Q,dist)
            Q.remove(u)
            if u == tgt:
                break
            if direction == -1:
                neighbours = self.get_node_by_ids(self.get_node_by_id(u).get_parent_ids())
            elif direction == 1:
                neighbours = self.get_node_by_ids(self.get_node_by_id(u).get_children_ids())
            else:
                neighbours = self.get_node_by_ids(self.get_node_by_id(u).get_parent_ids()) + self.get_node_by_ids(self.get_node_by_id(u).get_children_ids())
            for v in neighbours:
                idv = v.get_id()
                if idv not in dist.keys():
                    Q.append(idv)
                if idv not in dist.keys() or dist[idv] > dist[u] + 1:
                    dist[idv] = dist[u] + 1
                    prev[idv] = u
        return dist,prev
    
    def shortest_path(self, u, v, direction=None):
        '''
        Computes the shortest path from node u to node v.
        u: int; the id of the starting node.
        v: int; the id of the ending node.
        direction: Optional[int]; the direction to traverse (1 for forward, -1 for backward, default is None for both).
        return a tuple containing two elements: 
                 - dist[v] : An int representing the length of the shortest path. Returns None if there is no path.
                 - path : A list representing the shortest path from u to v. Returns None if there is no path.
        '''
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
        '''
        a: int; represent the id of the first node.
        b: int; represent the id of the second node.
        return : dict ; keys are nodes that are reachable from both node 1 and node 2,
                        values are tuples representing the distances from the two nodes to the key node.
        '''   
        dist_a, prev_a = self.dijkstra(a,direction=-1)
        dist_b, prev_b = self.dijkstra(b,direction=-1)
        dist=dict()
        for node in prev_a.keys():
            if node in prev_b.keys():
                dist[node] = (dist_a[node],dist_b[node])
        return dist
    

    def tri_top(self):
        '''
        Return a list of lists: where each sublist contains the ids of the nodes that belong to the same level.
        Computes the topological sorting of the graph.
        '''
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
        '''
        id: int; The id of the node whose depth needs to be found.
        return: int; The depth of the node in the graph.
        Find the depth of a given node in the graph. 
        '''
        tri = self.tri_top()
        k = 0
        for l in tri:
            if id in l:
                return k
            else: k += 1

    def prof(self):
        '''
        return: int; The depth of the deepest node in the circuit.
        Find the depth of the deepest node in the circuit.
        '''
        return len(self.tri_top()) - 1

    def max_path(self, u, v):
        '''
        u : int ; The id of the starting node.
        v : int ; The id of the ending node.
        return a tuple containing two elements: 
            1. A list representing the maximum path from u to v. If there are multiple maximum paths, it returns one of them.
            2. An integer representing the length of the maximum path.
        Computes the maximum path from node u to node v in a graph.
        '''
        tri = self.tri_top()
        k = self.n_Prof(u)
        dist = {}
        dist[u] = 0
        path = {}
        path[u] = [u]
        while ((v not in dist.keys())and(k < len(tri)-1)):
            k += 1
            for id in tri[k]:
                node = self.get_node_by_id(id)
                for i in node.get_parent_ids():
                    if i in dist.keys():
                        dist[id] = dist[i] + 1
                        path[id] = path[i] + [id]
        if v in dist.keys():
            return (path[v], dist[v])
        else:
            return None