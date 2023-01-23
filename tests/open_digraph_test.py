import sys
import os
root = os.path.normpath(os.path.join(__file__, './../..'))
sys.path.append(root)# allows us to fetch files from the project root
import unittest
from modules.open_digraph import *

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

class Open_DiagraphTest(unittest.TestCase):
    def setUp(self):
        self.n0 = node(0, 'a', {3:1, 4:1}, {1:1, 2:1})
        self.n1 = node(1, 'b', {0:1}, {2:2, 5:1})
        self.n2 = node(2, 'c', {0:1, 1:2}, {6:1})
        self.i0 = node(3, 'i0', {}, {0:1})
        self.i1 = node(4, 'i1', {}, {0:1})
        self.o0 = node(5, 'o0', {1:1}, {})
        self.o1 = node(6, 'o1', {2:1}, {})
        self.od = open_digraph([3,4], [5,6], [self.n0,self.n1,self.n2,self.i0,self.i1,self.o0,self.o1])

    def test_copy(self):
        self.assertIsNot(self.od.copy(),self.od)

if __name__ == '__main__': # the following code is called only when
    unittest.main() # precisely this file is run