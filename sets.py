Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets
a={4,6.7,"pooja",True,False}

a
{False, True, 'pooja', 4, 6.7}
type
<class 'type'>
type(a)
<class 'set'>
#add
a={4,5,6,7,8,9,10}
a.add(20)
a
{4, 5, 6, 7, 8, 9, 10, 20}
a.issubset(b)
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    a.issubset(b)
NameError: name 'b' is not defined
b={4,6,5,56,54,345,4,345}
a={4,5,3,5,3,54,3,6,6,6,5}
a.issubset(b)
False
a.issubset(a)
True
a.issuperset(a)
True
b.issuperset(b)
True
a={6,8,9,6,3,6,3,7,8,85,3}
a.duplicate
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    a.duplicate
AttributeError: 'set' object has no attribute 'duplicate'
a.duplicate(a)
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    a.duplicate(a)
AttributeError: 'set' object has no attribute 'duplicate'
print(a)
{3, 85, 6, 7, 8, 9}
a={1,2,3,4,5,6,7,8,9}
b={4,5,6,7,8,9}
a.union
<built-in method union of set object at 0x00000285ECC0A0A0>

a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 9}
a
{1, 2, 3, 4, 5, 6, 7, 8, 9}
b
{4, 5, 6, 7, 8, 9}
b.union(a)
{1, 2, 3, 4, 5, 6, 7, 8, 9}
#above is union
#intersection
a=
SyntaxError: invalid syntax
a={6,7,8,9,10,11,12}
b={6,7,8,34,534,534,53,5,34}
a.intersection(b)
{8, 6, 7}
b.intersection(a)
{8, 6, 7}
#update
a={2,3,4,5,6,7,8}
b={6,7,8,5,7,3,5,32,6}
a.update(b)
a
{32, 2, 3, 4, 5, 6, 7, 8}
a
{32, 2, 3, 4, 5, 6, 7, 8}
b.update(a)
b
{32, 2, 3, 4, 5, 6, 7, 8}
b
{32, 2, 3, 4, 5, 6, 7, 8}
#difference
a={1,2,3,4,5,6,7,8,9}
b={3,4,64,523,57,,6,52,3,7,6,3,43,345,34,43,1,2,3,4}
SyntaxError: invalid syntax
a.difference(b)
{1, 9}
b={3,4,64,523,57\,6,52,3,7,6,3,43,345,34,43,1,2,3,4}
SyntaxError: unexpected character after line continuation character
b={3,4,64,523,57,6,52,3,7,6,3,43,345,34,43,1,2,3,4}
a.difference(b)
{8, 9, 5}
b.difference(a)
{64, 34, 523, 43, 52, 345, 57}
a=
SyntaxError: invalid syntax
a={2,3,4,5,6,7,8,9}
b={10,12,2,3,4,4,5,6,67}
a.symmetric_difference(b)
{67, 7, 8, 10, 9, 12}
b.symmetric_difference(a)
{67, 7, 8, 9, 10, 12}
#above is symmetric difference
#differecne update
a={3,4,5,6,7,8,9}
b=
SyntaxError: invalid syntax
b={1,2,3,4,5,6,7,8,9}
a.difference_update(b)
a
set()

b.difference_update(a)
b
{1, 2, 3, 4, 5, 6, 7, 8, 9}
#intersection update
a={11,12,13,14,15,16,12,3,4,3,5,3,5}
b={11,1,2,1,3,4,2,4,56,3,56,34,6,32,24,3,5,4,34}
a.intersection_update(b)
a
{11, 3, 4, 5}

b.intersection_update(a)
b
{3, 11, 4, 5}
#symmetric difference update
a={5,6,7,8,9,10,1,2,3}
b={1,2,3,4,5,6}
a.symmetric_difference_update(b)
a
{4, 7, 8, 9, 10}
b.symmetric_difference_update(a)
b
{1, 2, 3, 5, 6, 7, 8, 9, 10}
#copy()
a={2,3,4,5,6,78}
a.copy()
{2, 3, 4, 5, 6, 78}
#clear()
a.clear()
a
set()
a.pop()
Traceback (most recent call last):
  File "<pyshell#94>", line 1, in <module>
    a.pop()
KeyError: 'pop from an empty set'
a={34,4,433,4,4,35,5,45}
a.pop()
433
a={1,2,3,4,5,6}
a.pop()
1
a.remove(5)
a
{2, 3, 4, 6}
a.discard(2)
a
{3, 4, 6}
>>> # above is remove or pop or discard
>>> #isidisjoin is always oppostite
>>> a={1,2,3,4,5,6}
>>> b={7,8,9}
>>> a.isdisjoint(b)
True
>>> a={12,3,4,5}
>>> b={1,2,3,4,5}
>>> a.isdisjoint(b)
False
>>> b.isdisjoint(a)
False
>>> a={3,4,5,6,7,8}
>>> len(a)
6
>>> a.index(6)
Traceback (most recent call last):
  File "<pyshell#114>", line 1, in <module>
    a.index(6)
AttributeError: 'set' object has no attribute 'index'
>>> a.count(3)
Traceback (most recent call last):
  File "<pyshell#115>", line 1, in <module>
    a.count(3)
AttributeError: 'set' object has no attribute 'count'
