"""
Python基础.025-可变与不可变类型 的 Docstring
在Python中，数据类型可以分为可变类型（mutable）和不可变类型（immutable）。
理解这两种类型的区别对于编写高效且正确的代码非常重要。
1. 不可变类型（Immutable Types）：
不可变类型的对象一旦创建，其内容就不能被修改。常见的不可变类型包括：
- 整数（int）
- 浮点数（float）
- 字符串（str）
- 元组（tuple）
示例代码：
a = 10
print(id(a))  # 输出a的id
a += 5
print(id(a))  # 输出a的id，发现id发生了变化，因为整数是不可变的
b = "Hello"
print(id(b))  # 输出b的id
b += " World"
print(id(b))  # 输出b的id，发现id发生了变化，因为字符串是不可变的
2. 可变类型（Mutable Types）：
可变类型的对象在创建后，其内容可以被修改。常见的可变类型包括：
- 列表（list）
- 字典（dict）
- 集合（set）
示例代码：
lst = [1, 2, 3]
print(id(lst))  # 输出lst的id
lst.append(4)
print(id(lst))  # 输出lst的id，发现id没有变化，因为列表是可变的
d = {'a': 1, 'b': 2}
print(id(d))  # 输出d的id
d['c'] = 3
print(id(d))  # 输出d的id，发现id没有变化，因为字典是可变的
3. 影响与注意事项：
- 可变类型在函数调用中传递时，函数内部对可变对象的修改会影响到函数外部的对象。
- 不可变类型在函数调用中传递时，函数内部对不可变对象的修改不会影响到函数外部的对象。
"""

# 示例代码
# 不可变类型示例
a = 10
print(id(a))  # 输出a的id
a += 5
print(id(a))  # 输出a的id，发现id发生了变化，因为整数是不可变的
b = "Hello"
print(id(b))  # 输出b的id
b += " World"
print(id(b))  # 输出b的id，发现id发生了变化，因为字符串是不可变的
# 可变类型示例
lst = [1, 2, 3] 
print(id(lst))  # 输出lst的id
lst.append(4)
print(id(lst))  # 输出lst的id，发现id没有变化，因为列表是可变的
d = {'a': 1, 'b': 2}
print(id(d))  # 输出d的id
d['c'] = 3
print(id(d))  # 输出d的id，发现id没有变化，因为字典是可变的
# 函数调用中的可变与不可变类型示例
def modify_immutable(x):
    print("Inside modify_immutable, id before:", id(x))
    x += 10
    print("Inside modify_immutable, id after:", id(x))
def modify_mutable(lst):
    print("Inside modify_mutable, id before:", id(lst))
    lst.append(100)
    print("Inside modify_mutable, id after:", id(lst))
num = 20
print("Before modify_immutable, id:", id(num))
modify_immutable(num)
print("After modify_immutable, id:", id(num))  # num的id没有变化
my_list = [1, 2, 3]
print("Before modify_mutable, id:", id(my_list))
modify_mutable(my_list)
print("After modify_mutable, id:", id(my_list))  # my_list的id没有变化，但内容被修改
print("Modified my_list:", my_list) # 输出: [1, 2, 3, 100]