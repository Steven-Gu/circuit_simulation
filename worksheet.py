from modules.open_digraph import *

n0 = node(0, 'a', {1:2}, {})
n1 = node(1, 'b', {}, {0:2})
od = open_digraph([1],[0],[n0,n1])
print(n0.copy())
print(n1)
print(od.copy())