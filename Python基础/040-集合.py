"""
Python基础.040-集合 的 Docstring
集合（Set）是Python中一种内置的数据类型，用于存储多个唯一的元素。
集合具有无序性和不重复性的特点，适用于需要快速查找、去重和数学集合操作的场景。
理解集合的基本操作和方法对于有效地使用集合非常重要。
1. 创建集合：
可以使用大括号{}或set()函数来创建集合。示例代码：
my_set = {1, 2, 3}
another_set = set([4, 5, 6])
2. 基本操作：
- 添加元素：使用add()方法添加单个元素，使用update()方法添加多个元素。
- 删除元素：使用remove()方法删除指定元素，使用discard()方法删除指定元素（不会引发错误），使用pop()方法随机删除一个元素。
- 清空集合：使用clear()方法清空集合。
示例代码：
my_set = {1, 2, 3}
my_set.add(4)
my_set.update([5, 6])
my_set.remove(2)
my_set.discard(10)  # 不会引发错误
popped_element = my_set.pop()
my_set.clear()
3. 集合运算：
集合支持多种数学集合运算，如并集、交集、差集和对称差集。示例代码：
set_a = {1, 2, 3}
set_b = {3, 4, 5}
union_set = set_a | set_b          # 并集
intersection_set = set_a & set_b   # 交集
difference_set = set_a - set_b     # 差集
symmetric_difference_set = set_a ^ set_b  # 对称差集
4. 集合方法：
集合提供了多种方法来进行操作，如issubset()、issuperset()和isdisjoint()等。示例代码：
set_a = {1, 2}
set_b = {1, 2, 3, 4}
print(set_a.issubset(set_b))      # True
print(set_b.issuperset(set_a))    # True
set_c = {5, 6}
print(set_a.isdisjoint(set_c))    # True
总结：
集合是Python中强大的数据结构，适用于存储唯一元素和执行集合运算。
通过理解集合的创建、基本操作和方法，可以更有效地利用集合来解决实际编程问题。
掌握集合的应用场景对于编写高效的代码非常有帮助。
"""

# 示例代码
# 创建集合示例
my_set = {1, 2, 3}
another_set = set([4, 5, 6])
print("My Set:", my_set)
print("Another Set:", another_set)
# 基本操作示例
my_set.add(4)
my_set.update([5, 6])
print("After adding elements:", my_set)
my_set.remove(2)
my_set.discard(10)  # 不会引发错误
print("After removing elements:", my_set)
popped_element = my_set.pop()
print("Popped Element:", popped_element)
print("After popping an element:", my_set)
my_set.clear()
print("After clearing the set:", my_set)
# 集合运算示例
set_a = {1, 2, 3}
set_b = {3, 4, 5}
union_set = set_a | set_b
intersection_set = set_a & set_b
difference_set = set_a - set_b
symmetric_difference_set = set_a ^ set_b
print("Union Set:", union_set)
print("Intersection Set:", intersection_set)
print("Difference Set:", difference_set)
print("Symmetric Difference Set:", symmetric_difference_set)
# 集合方法示例
set_a = {1, 2}
set_b = {1, 2, 3, 4}
print("Is set_a a subset of set_b?", set_a.issubset(set_b))
print("Is set_b a superset of set_a?", set_b.issuperset(set_a))
set_c = {5, 6}
print("Is set_a disjoint with set_c?", set_a.isdisjoint(set_c))