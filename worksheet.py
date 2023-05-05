from modules.open_digraph import *
from modules.node import node
from inspect import *
'''
n0 = node(0, 'a', {3:1, 4:1}, {1:1, 2:1})
n1 = node(1, 'b', {0:1}, {2:2, 5:1})
n2 = node(2, 'c', {0:1, 1:2}, {6:1})
i0 = node(3, 'i0', {}, {0:1})
i1 = node(4, 'i1', {}, {0:1})
o0 = node(5, 'o0', {1:1}, {})
o1 = node(6, 'o1', {2:1}, {})
od = open_digraph([3,4], [5,6], [n0,n1,n2,i0,i1,o0,o1])
print(od)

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

od.save_as_dot_file('dots/',False)
#od2 = open_digraph.from_dot_file('dots/Digraph.gv')
'''
'''
n0 = node(0,'a',{},{3:1})
n1 = node(1,'b',{},{5:1,4:1,8:1})
n2 = node(2,'c',{},{4:1})
n3 = node(3,'d',{0:1},{5:1,6:1,7:1})
n4 = node(4,'e',{1:1,2:1},{6:1})
n5 = node(5,'f',{3:1,1:1},{7:1})
n6 = node(6,'g',{3:1,4:1},{8:1,9:1})
n7 = node(7,'h',{3:1,5:1},{})
n8 = node(8,'i',{1:1,6:1},{})
n9 = node(9,'j',{6:1},{})
od = open_digraph([],[],[n0,n1,n2,n3,n4,n5,n6,n7,n8,n9])
od.display()
'''
#od.save_as_dot_file('dots/',True)
#od2 = open_digraph.from_dot_file('dots/Digraph.gv')
#print(od2==od)
"""
n0 = node(0,'a',{},{3:1})
n1 = node(1,'b',{},{5:1,4:1,8:1})
n2 = node(2,'c',{},{4:1})
n3 = node(3,'d',{0:1},{5:1,6:1,7:1})
n4 = node(4,'e',{1:1,2:1},{6:1})
n5 = node(5,'f',{3:1,1:1},{7:1})
n6 = node(6,'g',{3:1,4:1},{8:1,9:1})
n7 = node(7,'h',{3:1,5:1},{})
n8 = node(8,'i',{1:1,6:1},{})
n9 = node(9,'j',{6:1},{})
od = bool_circ([],[],[n0,n1,n2,n3,n4,n5,n6,n7,n8,n9])
od.save_as_dot_file('dots/',True)
print(od.is_well_formed())
"""
#od = bool_circ.random(10,1,4,5,'DAG')
#od = bool_circ.bool_circ_random(5,5,1)
#od = bool_circ.half_adder_N(0)
l = [1,1,1,0,0,1,0]
print(l)
l1 = bool_circ.encoder(l)
print(l1)
l2 = bool_circ.decoder(l1)
print(l2)
print(bool_circ.one_bit_check(l))
print(bool_circ.two_bits_check(l))
#od = bool_circ.parallel(bool_circ.adder_0(False),bool_circ.adder_0(False))
#od1.save_as_dot_file('dots/',False)
num1 = 999999
num2 = 999999
result = bool_circ.add_decimal_numbers(num1, num2)

#result.save_as_dot_file('dots/',True)
#print(result.tri_top())
print(f"{num1} + {num2} = {result}")
s1 = "((x0)&((x1)&(x2)))|((x1)&(~(x2)))"
s2 = "((x0)&(~(x1)))|(x2)"
od2,input_order = bool_circ.parse_parentheses(s1,s2)
#print(input_order)
#od2.save_as_dot_file('dots/',True)