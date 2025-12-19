"""
Python基础.005-变量的id与type 的 Docstring
变量的id与type是Python中两个重要的概念，理解它们有助于更好地掌握变量的行为和内存管理。
1. 变量的id：
在Python中，每个对象都有一个唯一的标识符，称为id。可以使用内置函数`id()`来获取变量的id。
id通常对应于对象在内存中的地址(但id并不是地址)。通过比较变量的id，可以判断两个变量是否引用同一个对象。
示例代码：
a = [1, 2, 3]
b = a
print(id(a))  # 输出a的id
print(id(b))  # 输出b的id，与a相同，因为b引用了a
c = [1, 2, 3]
print(id(c))  # 输出c的id，与a和b不同，因为c是一个新的对象
2. 变量的type：
变量的type表示变量所引用对象的类型。可以使用内置函数`type()`来获取变量的类型。了解变量的类型有助于理解变量的行为和可用的方法。
示例代码：
x = 10
print(type(x))  # 输出: <class 'int'>
y = "Hello"
print(type(y))  # 输出: <class 'str'>
z = [1, 2, 3]
print(type(z))  # 输出: <class 'list'>
综合示例：
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print("a的id:", id(a))
print("b的id:", id(b))
print("c的id:", id(c))
print("a的类型:", type(a))
print("b的类型:", type(b))
print("c的类型:", type(c))
# 修改b的内容
b.append(4)
print("修改后a的内容:", a)  # a也被修改了，因为b引用了a
print("修改后c的内容:", c)  # c未被修改 ，因为c是一个独立的对象
"""
# 示例代码
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print("a的id:", id(a))
print("b的id:", id(b))
print("c的id:", id(c))
print("a的类型:", type(a))
print("b的类型:", type(b))
print("c的类型:", type(c))
# 修改b的内容
b.append(4)
print("修改后a的内容:", a)  # a也被修改了，因为b引用了a
print("修改后c的内容:", c)  # c未被修改 ，因为c是一个独立的对象