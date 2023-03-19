class open_digraph_path:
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
                neighbours = self.get_node_by_ids(self.get_node_by_id(u).get_parent_ids())
            elif direction == 1:
                neighbours = self.get_node_by_ids(self.get_node_by_id(u).get_children_ids())
            else:
                neighbours = self.get_node_by_ids(self.get_node_by_id(u).get_parent_ids()).extend(self.get_node_by_ids(self.get_node_by_id(u).get_children_ids()))
            for v in neighbours:
                idv = v.get_id()
                if idv not in dist.keys():
                    Q.append(idv)
                if idv not in dist.keys() or dist[v] > dist[u] + 1:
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
        currunt_graph = self.copy()
        while currunt_graph.nodes :
            l = []
            for id in currunt_graph.nodes.keys() :
                if self.get_node_by_id(id).parents == {} :
                    l.append(id)
            if l==[]:
                raise ValueError("est cyclique!")
            currunt_graph.remove_nodes_by_id(l)
            tri.append(l)
        return tri
    
    def n_Prof(id,self):
        tri = self.tri_top()
        k = 0
        for l in tri:
            if id in l:
                return k
            else: k += 1

    def prof(self):
        return len(self.tri_top()) - 1

    def max_path(self, u, v):
        tri = self.tri_top()
        k = self.n_prof(u)
        dist = {}
        dist[u] = 0
        prev = {}
        prev[u] = []
        while v not in dist.keys():
            k+=1
            for id in tri[k]:
                node = self.get_node_by_id(id)
                #check if it has a parent in dist
                for i in node.get_parent_ids():
                    if i in dist.keys():
                        dist[id] = dist[i] + 1
                        prev[id] = prev[i].append(id)
        return (prev[v],dist[v])