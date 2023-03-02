from modules.open_digraph import *
from inspect import *

n0 = node(0, 'a', {3:1, 4:1}, {1:1, 2:1})
n1 = node(1, 'b', {0:1}, {2:2, 5:1})
n2 = node(2, 'c', {0:1, 1:2}, {6:1})
i0 = node(3, 'i0', {}, {0:1})
i1 = node(4, 'i1', {}, {0:1})
o0 = node(5, 'o0', {1:1}, {})
o1 = node(6, 'o1', {2:1}, {})
od = open_digraph([3,4], [5,6], [n0,n1,n2,i0,i1,o0,o1])
'''print(od)

print('Class node:')
for method in dir(node):
    print(method)
    print(getdoc(eval('node.'+method)))
    print()

print('\n Class open_method:')
for method in dir(open_digraph):
    print(method)
    print(getdoc(eval('open_digraph.'+method)))
    print()
'''
od.save_as_dot_file('dots/',False)
od2 = open_digraph.from_dot_file('dots/Digraph.gv')
print(od2)
print(od)