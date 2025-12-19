"""
Python基础.024-算数运算与比较运算 的 Docstring
在Python中，算数运算和比较运算是两种基本的操作类型，用于处理数值计算和对象比较。
1. 算数运算：
Python支持多种算数运算符，包括加法（+）、减法（-）、乘法（*）、除法（/）、整数除法（//）、取余（%）和幂运算（**）。
这些运算符可以用于整数、浮点数和复数等数值类型。
示例代码：
a = 10
b = 3
print(a + b)  # 输出: 13
print(a - b)  # 输出: 7
print(a * b)  # 输出: 30
print(a / b)  # 输出: 3.3333333333333335
print(a // b) # 输出: 3
print(a % b)  # 输出: 1
print(a ** b) # 输出: 1000
2. 比较运算：
比较运算符用于比较两个对象的值，返回布尔值True或False。
常用的比较运算符包括等于（==）、不等于（!=）、大于（>）、小于（<）、大于等于（>=）和小于等于（<=）。
示例代码：
x = 5
y = 10
print(x == y)  # 输出: False
print(x != y)  # 输出: True
print(x > y)   # 输出: False
print(x < y)   # 输出: True
print(x >= y)  # 输出: False
print(x <= y)  # 输出: True
3. 综合示例：
a = 15
b = 4
# 算数运算
sum_result = a + b
diff_result = a - b
prod_result = a * b
div_result = a / b
mod_result = a % b
pow_result = a ** b
print("算数运算结果:")
print("加法:", sum_result)
print("减法:", diff_result)
print("乘法:", prod_result)
print("除法:", div_result)
print("取余:", mod_result)
print("幂运算:", pow_result)
# 比较运算
print("比较运算结果:")
print("a == b:", a == b)
print("a != b:", a != b)
print("a > b:", a > b)
print("a < b:", a < b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)
总结：
- 算数运算用于数值计算，支持多种运算符。
- 比较运算用于对象比较，返回布尔值。
理解和掌握这些运算对于编写有效的Python代码非常重要。
"""

# 示例代码
a = 15
b = 4
# 算数运算
sum_result = a + b
diff_result = a - b
prod_result = a * b
div_result = a / b
mod_result = a % b
pow_result = a ** b
print("算数运算结果:")
print("加法:", sum_result)
print("减法:", diff_result)
print("乘法:", prod_result)
print("除法:", div_result)
print("取余:", mod_result)
print("幂运算:", pow_result)
# 比较运算
print("比较运算结果:")
print("a == b:", a == b)
print("a != b:", a != b)
print("a > b:", a > b)
print("a < b:", a < b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)
# 进一步验证算数与比较运算结合使用
c = (a + b) * 2
print("c的值:", c)
print("c > 30:", c > 30)
print("c == 38:", c == 38)