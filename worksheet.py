from modules.open_digraph import *
from inspect import *

n0 = node(0, 'a', {1:2}, {})
n1 = node(1, 'b', {}, {0:2})
od = open_digraph([1],[0],[n0,n1])
print(n0.copy())
print(n1)
print(od.copy())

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
