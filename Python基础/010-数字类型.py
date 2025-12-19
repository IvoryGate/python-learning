"""
Python基础.010-数字类型 的 Docstring
数字类型是Python中用于表示数值的基本数据类型，主要包括整数（int）、浮点数（float）和复数（complex）。
理解数字类型及其操作对于进行数学计算和数据处理非常重要。
1. 整数（int）：
整数是没有小数部分的数字，可以是正数、负数或零。在Python中，整数的大小仅受限于可用内存。
示例代码：
a = 10
b = -5
c = 0
print(type(a))  # 输出: <class 'int'>
2. 浮点数（float）：
浮点数是带有小数部分的数字，用于表示实数。在Python中，浮点数通常遵循IEEE 754标准。
示例代码：
x = 3.14
y = -0.001
z = 2.0
print(type(x))  # 输出: <class 'float'>
3. 复数（complex）：
复数由实部和虚部组成，表示形式为a + bj，其中a是实部，b是虚部，j是虚数单位。在Python中，可以使用complex类型表示复数。
示例代码：
p = 2 + 3j
q = complex(1, -1)
print(type(p))  # 输出: <class 'complex'>
4. 数字类型的运算：
Python支持各种数字类型的运算，包括加法、减法、乘法、除法、取模等。不同类型的数字在运算时会自动进行类型转换。
示例代码：
a = 10        # 整数
b = 3.5       # 浮点数
c = a + b     # 自动转换为浮点数
print(c)      # 输出: 13.5
d = 2 + 3j    # 复数
e = 1 + 4j
f = d + e     # 复数运算
print(f)      # 输出: (3+7j)
总结：
- 整数（int）用于表示没有小数部分的数字。
- 浮点数（float）用于表示带有小数部分的数字。
- 复数（complex）用于表示包含实部和虚部的数字。
- Python支持多种数字类型的运算，并会自动进行类型转换。
理解数字类型及其操作对于有效地使用Python进行数值计算非常重要。
"""

# 示例代码
# 整数示例
a = 10
b = -5
c = 0
print(type(a))  # 输出: <class 'int'>
# 浮点数示例
x = 3.14
y = -0.001
z = 2.0
print(type(x))  # 输出: <class 'float'>
# 复数示例
p = 2 + 3j
q = complex(1, -1)
print(type(p))  # 输出: <class 'complex'>
# 数字类型的运算示例
a = 10        # 整数
b = 3.5       # 浮点数
c = a + b     # 自动转换为浮点数
print(c)      # 输出: 13.5
d = 2 + 3j    # 复数
e = 1 + 4j
f = d + e     # 复数运算
print(f)      # 输出: (3+7j)