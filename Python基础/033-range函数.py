"""
Python基础.033-range函数 的 Docstring
range()函数是Python中用于生成整数序列的内置函数，常用于循环控制和迭代操作。
它返回一个不可变的序列类型，通常与for循环结合使用。
1. 基本语法：
range(start, stop[, step])
- start：序列的起始值，默认为0（包含）。
- stop：序列的结束值（不包含）。
- step：步长，默认为1，可以为正数或负数。
示例代码：
for i in range(5):
    print("Number:", i)
2. 使用范围：
range()函数可以生成从start到stop的整数序列，步长为step。示例代码：
for i in range(2, 10, 2):
    print("Even Number:", i)
3. 负步长：
range()函数也支持负步长，用于生成递减的整数序列。示例代码：
for i in range(10, 0, -2):
    print("Decreasing Even Number:", i)
4. 转换为列表或元组：
可以使用list()或tuple()函数将range对象转换为列表或元组。示例代码：
numbers_list = list(range(5))
print("Numbers List:", numbers_list)
numbers_tuple = tuple(range(5))
print("Numbers Tuple:", numbers_tuple)
5. 应用场景：
- 循环控制：常用于for循环中遍历一定范围内的整数。
- 索引访问：用于生成索引以访问序列中的元素。
- 生成数列：用于生成特定范围和步长的数列。
总结：
range()函数是生成整数序列的强大工具。
通过合理设置start、stop和step参数，可以灵活地生成所需的整数序列。
理解和掌握range()函数对于编写高效的循环和迭代操作至关重要。
"""

# 示例代码
# 基本用法示例
for i in range(5):
    print("Number:", i)
# 使用范围示例
for i in range(2, 10, 2):
    print("Even Number:", i)
# 负步长示例
for i in range(10, 0, -2):
    print("Decreasing Even Number:", i)
# 转换为列表或元组示例
numbers_list = list(range(5))
print("Numbers List:", numbers_list)
numbers_tuple = tuple(range(5))
print("Numbers Tuple:", numbers_tuple)
# 应用场景示例：索引访问
fruits = ['apple', 'banana', 'cherry']
for index in range(len(fruits)):
    print(f"Fruit at index {index}:", fruits[index])
# 应用场景示例：生成数列
squares = [x**2 for x in range(10)]
print("Squares List:", squares)
# 应用场景示例：循环控制
for i in range(1, 6):
    print("Loop iteration:", i)
# 应用场景示例：倒序遍历
for i in range(5, 0, -1):
    print("Countdown:", i)