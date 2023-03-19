import sys
import os
root = os.path.normpath(os.path.join(__file__, './../..'))
sys.path.append(root)# allows us to fetch files from the project root
import unittest
from modules.open_digraph import open_digraph
from modules.node import node

class InitTest(unittest.TestCase):
    def test_init_node(self):
        n0 = node(0, 'i', {}, {1:1})
        self.assertEqual(n0.id, 0)
        self.assertEqual(n0.label, 'i')
        self.assertEqual(n0.parents, {})
        self.assertEqual(n0.children, {1:1})
        self.assertIsInstance(n0, node)

    def test_init_open_digraph(self):
        n0 = node(0, 'i', {}, {1:1})
        n1 = node(1, 'k', {}, {3:5})
        od = open_digraph([1,2,5],[3,2,7],[n0,n1])
        empty = open_digraph.empty()
        self.assertEqual(od.inputs, [1, 2, 5])
        self.assertEqual(od.outputs, [3, 2, 7])
        self.assertEqual(od.nodes,{0:n0,1:n1})
        self.assertIsInstance(od,open_digraph)
        self.assertEqual(empty.inputs, [])
        self.assertEqual(empty.outputs, [])
        self.assertEqual(empty.nodes,dict())
        self.assertIsInstance(empty,open_digraph)


class NodeTest(unittest.TestCase):
    def setUp(self):
        self.n0 = node(0, 'a', [], [1])
    def test_get_id(self):
        self.assertEqual(self.n0.get_id(), 0)
    def test_get_label(self):
        self.assertEqual(self.n0.get_label(), 'a')
    def test_copy(self):
        self.assertIsNot(self.n0.copy(),self.n0)
    def test_set(self):
        n1 = node(0, 'a', {3:1, 4:1}, {1:1, 2:1})
        n = node(3,'k',{},{})
        n.set_children_ids({1:1, 2:1})
        n.set_parent_ids({3:1, 4:1})
        n.set_id(0)
        n.set_label('a')
        self.assertIsNot(n,n1)
    
    def test_add(self):
        n1 = node(1, 'b', {0:1}, {2:2, 5:1})
        n = node(1,'b',{},{})
        n.add_children_id(2)
        n.add_children_id(2)
        n.add_children_id(5)
        n.add_parent_id(0)
        self.assertIsNot(n,n1)



class Open_DiagraphTest(unittest.TestCase):
    def setUp(self):
        self.n0 = node(0, 'a', {3:1, 4:1}, {1:1, 2:1})
        self.n1 = node(1, 'b', {0:1}, {2:2, 5:1})
        self.n2 = node(2, 'c', {0:1, 1:2}, {6:1})
        self.i0 = node(3, 'i0', {}, {0:1})
        self.i1 = node(4, 'i1', {}, {0:1})
        self.o0 = node(5, 'o0', {1:1}, {})
        self.o1 = node(6, 'o1', {2:1}, {})
        self.empty = open_digraph.empty()
        self.od = open_digraph([3,4], [5,6], [self.n0,self.n1,self.n2,self.i0,self.i1,self.o0,self.o1])
        self.od1 = open_digraph([3,4,1], [5,6], [self.n0,self.n1,self.n2,self.i0,self.i1,self.o0,self.o1])
        self.od2 = open_digraph([3,4], [5,6,2], [self.n0,self.n1,self.n2,self.i0,self.i1,self.o0])



    def test_copy(self):
        self.assertIsNot(self.od.copy(),self.od)
        self.assertIsNot(self.empty.copy(), self.empty)
    
    def test_edge(self):
        odn = self.od.copy()
        odn.add_edge(0,3)
        odn.add_edge(0,4)
        self.assertEqual(odn.get_input_ids(), [])
        odn.add_edge(5,1)
        odn.add_edge(6,2)
        self.assertEqual(odn.get_output_ids(), [])

    def test_addnode(self):
        odn = self.od.copy()
        odn.add_node('s',{2:1},{0:1})
        k = odn.get_id_node_map()
        for i in k.keys():
            if(i > 6): n = i
        
        n0 = node(0, 'a', {3:1, 4:1, n:1}, {1:1, 2:1})
        nn = node(0, 'a', {3:1, 4:1, n:1}, {1:1, 2:1})
        n1 = node(1, 'b', {0:1}, {2:2, 5:1})
        n2 = node(2, 'c', {0:1, 1:2}, {6:1, n:1})
        i0 = node(3, 'i0', {}, {0:1})
        i1 = node(4, 'i1', {}, {0:1})
        o0 = node(5, 'o0', {1:1}, {})
        o1 = node(6, 'o1', {2:1}, {})
        s = node(n,'s',{2:1},{0:1})
        odc = open_digraph([3,4], [5,6], [n0,n1,n2,i0,i1,o0,o1,s])
        self.assertEqual(odn,odc)
        

    def test_wellformed(self):
        self.assertEqual(self.od.is_well_formed(),True)
        self.assertEqual(self.empty.is_well_formed(),True)
        self.assertEqual(self.od1.is_well_formed(),False)
        self.assertEqual(self.od2.is_well_formed(),False)
        n0 = node(0, 'a', {3:2, 4:1}, {1:1, 2:1})
        n1 = node(1, 'b', {0:1}, {2:2, 5:1})
        n2 = node(2, 'c', {0:1, 1:2}, {6:1})
        i0 = node(3, 'i0', {}, {0:1})
        i1 = node(4, 'i1', {}, {0:1})
        o0 = node(5, 'o0', {1:1}, {})
        o1 = node(6, 'o1', {2:1}, {})
        od = open_digraph([3,4], [5,6], [n0,n1,n2,i0,i1,o0,o1])
        self.assertEqual(od.is_well_formed(),False)

    def test_add_delete_node(self):
        odn = self.od.copy()
        odn.remove_nodes_by_id(0)
        odn.assert_is_well_formed()
        odn.add_node('a', {3:1, 4:1}, {1:1, 2:1})
        odn.assert_is_well_formed()
    
    def test_add_edge(self):
        odn = self.od.copy()
        odn.add_edge(1,2)
        odn.assert_is_well_formed()
        odn.remove_edges((1,2),(1,2))
        odn.assert_is_well_formed()

    def test_add_input(self):
        odn = self.od.copy()
        odn.add_input_node(0)
        odn.assert_is_well_formed()
        odn.add_output_node(2)
        odn.assert_is_well_formed()
        odn.add_input_node(3)
        odn.assert_is_well_formed()


class Dot_Test(unittest.TestCase):
    def setUp(self):
        self.n0 = node(0,'a',{},{3:1})
        self.n1 = node(1,'b',{},{5:1,4:1,8:1})
        self.n2 = node(2,'c',{},{4:1})
        self.n3 = node(3,'d',{0:1},{5:1,6:1,7:1})
        self.n4 = node(4,'e',{1:1,2:1},{6:1})
        self.n5 = node(5,'f',{3:1,1:1},{7:1})
        self.n6 = node(6,'g',{3:1,4:1},{8:1,9:1})
        self.n7 = node(7,'h',{3:1,5:1},{})
        self.n8 = node(8,'i',{1:1,6:1},{})
        self.n9 = node(9,'j',{6:1},{})
        self.od = open_digraph([],[],[self.n0,self.n1,self.n2,self.n3,self.n4,self.n5,self.n6,self.n7,self.n8,self.n9])
    
    def TestSaveAndRead(self):
        self.od.save_as_dot_file('dots/',True)
        od2 = open_digraph.from_dot_file('dots/Digraph.gv')
        self.assertEqual(self.od,od2)

class Path_Test(unittest.TestCase):
    def setUp(self):
        self.n0 = node(0,'a',{},{3:1})
        self.n1 = node(1,'b',{},{5:1,4:1,8:1})
        self.n2 = node(2,'c',{},{4:1})
        self.n3 = node(3,'d',{0:1},{5:1,6:1,7:1})
        self.n4 = node(4,'e',{1:1,2:1},{6:1})
        self.n5 = node(5,'f',{3:1,1:1},{7:1})
        self.n6 = node(6,'g',{3:1,4:1},{8:1,9:1})
        self.n7 = node(7,'h',{3:1,5:1},{})
        self.n8 = node(8,'i',{1:1,6:1},{})
        self.n9 = node(9,'j',{6:1},{})
        self.od = open_digraph([],[],[self.n0,self.n1,self.n2,self.n3,self.n4,self.n5,self.n6,self.n7,self.n8,self.n9])

    def test_Dijkstra(self):
        d4 = ({4: 0, 1: 1, 2: 1, 6: 1, 5: 2, 8: 2, 3: 2, 9: 2, 7: 3, 0: 3}, {1: 4, 2: 4, 6: 4, 5: 1, 8: 1, 3: 6, 9: 6, 7: 5, 0: 3})
        d9 = ({9: 0, 6: 1, 3: 2, 4: 2, 8: 2, 0: 3, 5: 3, 7: 3, 1: 3, 2: 3}, {6: 9, 3: 6, 4: 6, 8: 6, 0: 3, 5: 3, 7: 3, 1: 4, 2: 4})
        d0 = ({0: 0, 3: 1, 5: 2, 6: 2, 7: 2, 1: 3, 4: 3, 8: 3, 9: 3, 2: 4}, {3: 0, 5: 3, 6: 3, 7: 3, 1: 5, 4: 6, 8: 6, 9: 6, 2: 4})
        self.assertEqual(self.od.dijkstra(9),d9)
        self.assertEqual(self.od.dijkstra(4),d4)
        self.assertEqual(self.od.dijkstra(0),d0)
        
    def test_tri_top(self):
        l = [[0, 1, 2], [3, 4], [5, 6], [7, 8, 9]]
        self.assertEqual(self.od.tri_top(),l)

    def test_prof(self):
        self.assertEqual(self.od.prof(),3)

    def test_n_prof(self):
        self.assertEqual(self.od.n_Prof(0),0)
        self.assertEqual(self.od.n_Prof(4),1)
        self.assertEqual(self.od.n_Prof(5),2)
        self.assertEqual(self.od.n_Prof(7),3)

    def test_max_path(self):
        self.assertEqual(self.od.max_path(0,5),([0, 3, 5], 2))
        self.assertEqual(self.od.max_path(1,5),([1, 5], 1))
        self.assertEqual(self.od.max_path(3,9),([3, 6, 9], 2))
        self.assertEqual(self.od.max_path(7,9),None)

if __name__ == '__main__': # the following code is called only when
    unittest.main() # precisely this file is run
