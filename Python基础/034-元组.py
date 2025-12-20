"""
Python基础.034-元组 的 Docstring
元组（tuple）是Python中的一种内置数据类型，用于存储有序的不可变元素集合。与列表（list）类似，元组可以包含多个元素，但一旦创建后，其内容不能被修改。理解元组的特性和用法对于编写高效且安全的代码非常重要。
1. 创建元组：
元组可以通过圆括号()来创建，元素之间用逗号分隔。示例代码：
# 创建一个包含多个元素的元组
my_tuple = (1, 2, 3, 'a', 'b', 'c')
# 创建一个单元素元组，必须在元素后加逗号
single_element_tuple = (5,)
2. 访问元组元素：
可以通过索引访问元组中的元素，索引从0开始。示例代码：
my_tuple = (10, 20, 30, 40)
print(my_tuple[0])  # 输出第一个元素：10
print(my_tuple[2])  # 输出第三个元素：30
3. 元组的不可变性：
元组一旦创建，其内容不能被修改。这意味着不能添加、删除或更改元组中的元素。示例代码：
my_tuple = (1, 2, 3)
# 以下操作都会引发错误
# my_tuple[0] = 10  # TypeError: 'tuple' object does not support item assignment
# my_tuple.append(4)  # AttributeError: 'tuple' object has no attribute 'append'
4. 元组的常用操作：
虽然元组是不可变的，但可以进行一些常用操作，如连接、重复和切片。示例代码：
tuple1 = (1, 2, 3)
tuple2 = ('a', 'b', 'c')
# 连接元组
combined_tuple = tuple1 + tuple2
print(combined_tuple)  # 输出：(1, 2, 3, 'a', 'b', 'c')
# 重复元组
repeated_tuple = tuple1 * 2
print(repeated_tuple)  # 输出：(1, 2, 3, 1, 2, 3)
# 切片元组
sliced_tuple = combined_tuple[1:4]
print(sliced_tuple)  # 输出：(2, 3, 'a')
5. 元组的应用场景：
- 数据保护：由于元组是不可变的，可以用来保护数据不被意外修改。
- 多值返回：函数可以使用元组来返回多个值。
- 作为字典的键：由于元组是不可变的，可以用作字典的键。
总结：
元组是Python中重要的数据结构，具有不可变性和有序性的特点。
通过理解元组的创建、访问和常用操作，可以更好地利用元组来编写高效且安全的代码。
掌握元组的应用场景对于解决实际编程问题非常有帮助。
"""

# 示例代码
# 创建元组示例
my_tuple = (1, 2, 3, 'a', 'b', 'c')
single_element_tuple = (5,)
print("My Tuple:", my_tuple)
print("Single Element Tuple:", single_element_tuple)
# 访问元组元素示例
print("First element of my_tuple:", my_tuple[0])
print("Third element of my_tuple:", my_tuple[2])
# 元组的常用操作示例
tuple1 = (1, 2, 3)
tuple2 = ('a', 'b', 'c')
combined_tuple = tuple1 + tuple2
print("Combined Tuple:", combined_tuple)
repeated_tuple = tuple1 * 2
print("Repeated Tuple:", repeated_tuple)
sliced_tuple = combined_tuple[1:4]
print("Sliced Tuple:", sliced_tuple)
# 元组的应用场景示例：多值返回
def get_coordinates():
    return (10, 20) # 返回一个元组
coords = get_coordinates()
print("Coordinates:", coords)
x, y = get_coordinates() # 元组解包
print("X:", x, "Y:", y)
# 元组的应用场景示例：作为字典的键
my_dict = {(1, 2): "Point A", (3, 4): "Point B"}
print("Dictionary with tuple keys:", my_dict)
print("Value for key (1, 2):", my_dict[(1, 2)])