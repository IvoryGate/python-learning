"""
Python基础.015-布尔类型 的 Docstring
布尔类型（Boolean）是Python中的一种基本数据类型，用于表示真（True）和假（False）两种状态。布尔类型在逻辑运算、条件判断和控制流程中起着重要作用。
1. 布尔值：
Python中有两个布尔值：True和False。它们分别表示逻辑上的真和假。布尔值是关键字，首字母必须大写。
示例代码：
a = True
b = False
print(a)  # 输出: True
print(b)  # 输出: False
2. 布尔运算：
Python支持多种布尔运算符，包括与（and）、或（or）和非（not）。
- 与（and）：当两个操作数都为True时，结果为True，否则为False。
- 或（or）：当至少有一个操作数为True时，结果为True，否则为False。
- 非（not）：将True变为False，将False变为True。
示例代码：
x = True
y = False
print(x and y)  # 输出: False
print(x or y)   # 输出: True
print(not x)    # 输出: False
3. 布尔类型在条件判断中的应用：
布尔类型常用于条件判断语句中，如if语句和while循环。条件表达式的结果通常是布尔值。
示例代码：
age = 18
if age >= 18:
    print("成年人")  # 输出: 成年人
else:
    print("未成年人")
4. 布尔类型与其他数据类型的转换：
在Python中，其他数据类型可以转换为布尔类型。以下是一些常见的转换规则：
- 数字类型：非零数字转换为True，零转换为False。
- 字符串类型：非空字符串转换为True，空字符串转换为False。
- 列表、元组、字典等容器类型：非空容器转换为True，空容器转换为False。
示例代码：
print(bool(10))        # 输出: True
print(bool(0))         # 输出: False
print(bool("Hello"))   # 输出: True
print(bool(""))        # 输出: False
print(bool([1, 2, 3])) # 输出: True
print(bool([]))        # 输出: False
总结：
- 布尔类型用于表示真（True）和假（False）两种状态。
- 布尔运算符包括与（and）、或（or）和非（not）。
- 布尔类型在条件判断和控制流程中广泛应用。
- 其他数据类型可以转换为布尔类型，遵循特定的转换规则。
理解布尔类型及其操作对于编写有效的Python代码非常重要。
"""

# 示例代码
# 布尔值示例
a = True
b = False
print(a)  # 输出: True
print(b)  # 输出: False
# 布尔运算示例
x = True
y = False
print(x and y)  # 输出: False
print(x or y)   # 输出: True
print(not x)    # 输出: False
# 条件判断示例
age = 18
if age >= 18:
    print("成年人")  # 输出: 成年人
else:
    print("未成年人")
# 布尔类型转换示例
print(bool(10))        # 输出: True
print(bool(0))         # 输出: False
print(bool("Hello"))   # 输出: True
print(bool(""))        # 输出: False
print(bool([1, 2, 3])) # 输出: True
print(bool([]))        # 输出: False