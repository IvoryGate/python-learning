"""
Python基础.036-数字类型与进制转换 的 Docstring
在Python中，数字类型主要包括整数（int）、浮点数（float）和复数（complex）。此外，Python还支持多种进制表示法，如二进制、八进制和十六进制。理解这些数字类型及其进制转换对于进行数值计算和数据处理非常重要。
1. 数字类型：
- 整数（int）：表示没有小数部分的数字，可以是正数、负数或零。例如：-10, 0, 25。
- 浮点数（float）：表示带有小数部分的数字。例如：3.14, -0.001, 2.0。
- 复数（complex）：表示具有实部和虚部的数字，虚部以j或J表示。例如：2 + 3j, -1 - 4J。
示例代码：
a = 10          # 整数
b = 3.14        # 浮点数
c = 2 + 3j      # 复数
print(type(a), type(b), type(c))
2. 进制表示法：
Python支持多种进制表示法，分别为：
- 二进制（binary）：以0b或0B开头。例如：0b1010表示十进制的10。
- 八进制（octal）：以0o或0O开头。例如：0o12表示十进制的10。
- 十六进制（hexadecimal）：以0x或0X开头。例如：0xA表示十进制的10。
示例代码：
bin_num = 0b1010    # 二进制
oct_num = 0o12      # 八进制
hex_num = 0xA       # 十六进制
print(bin_num, oct_num, hex_num)
3. 进制转换：
可以使用内置函数将数字从一种进制转换为另一种进制：
- bin(x)：将整数x转换为二进制字符串。
- oct(x)：将整数x转换为八进制字符串。
- hex(x)：将整数x转换为十六进制字符串。
示例代码：
num = 10
print("Binary:", bin(num))    # 输出：0b1010
print("Octal:", oct(num))     # 输出：0o12
print("Hexadecimal:", hex(num)) # 输出：0xa
4. 数字运算：
Python支持各种数字运算，包括加法、减法、乘法、除法、取模、幂运算等。示例代码：
x = 15
y = 4
print("Addition:", x + y)        # 加法
print("Subtraction:", x - y)     # 减法
print("Multiplication:", x * y)  # 乘法
print("Division:", x / y)        # 除法
print("Modulus:", x % y)         # 取模
print("Exponentiation:", x ** y) # 幂运算
5. 数字类型转换：
可以使用内置函数将数字类型进行转换：
- int(x)：将x转换为整数。
- float(x)：将x转换为浮点数。
- complex(x, y)：将x和y转换为复数。
示例代码：
a = 5.7
b = int(a)          # 转换为整数
c = float(b)       # 转换为浮点数
d = complex(b, 3)  # 转换为复数
print(b, c, d)
总结：
数字类型和进制转换是Python编程中的基础知识。
通过理解不同的数字类型及其表示方法，可以更有效地进行数值计算和数据处理。
掌握进制转换和数字运算对于解决实际编程问题非常有帮助。
"""

# 示例代码
# 数字类型示例
a = 10          # 整数
b = 3.14        # 浮点数
c = 2 + 3j      # 复数
print(type(a), type(b), type(c))
# 进制表示法示例
bin_num = 0b1010    # 二进制
oct_num = 0o12      # 八进制
hex_num = 0xA       # 十六进制
print(bin_num, oct_num, hex_num)
# 进制转换示例
num = 10
print("Binary:", bin(num))    # 输出：0b1010
print("Octal:", oct(num))     # 输出：0o12
print("Hexadecimal:", hex(num)) # 输出：0xa
# 数字运算示例
x = 15
y = 4
print("Addition:", x + y)        # 加法
print("Subtraction:", x - y)     # 减法
print("Multiplication:", x * y)  # 乘法
print("Division:", x / y)        # 除法
print("Modulus:", x % y)         # 取模
print("Exponentiation:", x ** y) # 幂运算
# 数字类型转换示例
a = 5.7
b = int(a)          # 转换为整数
c = float(b)       # 转换为浮点数
d = complex(b, 3)  # 转换为复数
print(b, c, d)