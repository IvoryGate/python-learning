"""
Python基础.006-is与==的区别 的 Docstring
在Python中，`is`和`==`都是用于比较两个对象的，但它们的比较方式不同。
1. `is`运算符：
`is`用于比较两个对象的身份（identity），即它们是否引用同一个内存地址。换句话说，`is`检查的是两个变量是否指向同一个对象。
示例代码：
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print(a is b)  # 输出: True，因为b引用了a
print(a is c)  # 输出: False，因为c是一个新的对象，虽然内容相同
2. `==`运算符：
`==`用于比较两个对象的值（value），即它们的内容是否相等。`==`检查的是两个变量所引用对象的值是否相同。
示例代码：
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print(a == b)  # 输出: True，因为b引用了a，内容相同
print(a == c)  # 输出: True，因为c的内容与a相同
综合示例：
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print("使用is比较:")
print(a is b)  # True
print(a is c)  # False
print("使用==比较:")
print(a == b)  # True
print(a == c)  # True
总结：
- 使用`is`比较的是对象的身份，检查它们是否是同一个对象。
- 使用`==`比较的是对象的值，检查它们的内容是否相等。
理解这两者的区别对于正确使用Python中的比较操作非常重要。
"""

# 示例代码
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print("使用is比较:")
print(a is b)  # True
print(a is c)  # False
print("使用==比较:")
print(a == b)  # True
print(a == c)  # True
# 进一步验证身份和相等性
x = 1000
y = 1000
print("整数使用is比较:")
print(x is y)  # 结果可能是False，因为大整数可能不会被缓存
print("整数使用==比较:")
print(x == y)  # True，因为值相等