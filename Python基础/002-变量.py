"""
Python基础.002-变量 的 Docstring
变量是用于存储数据的命名空间。在Python中，变量不需要声明类型，可以直接赋值使用。变量名应遵循一定的命名规则，如不能以数字开头，不能使用Python的保留字等。
变量的赋值使用等号（=），左侧是变量名，右侧是要存储的值。例如：
x = 10
name = "Alice"
可以通过变量名来访问和修改存储的值：
print(x)        # 输出: 10
name = "Bob"   # 修改变量name的值
print(name)    # 输出: Bob
变量还可以同时赋值多个值：
a, b, c = 1, 2, 3
print(a, b, c)  # 输出: 1 2 3
此外，Python支持动态类型，可以在运行时改变变量的类型：
x = 10        # x是整数
x = "Hello"   # 现在x是字符串
print(x)      # 输出: Hello
变量在Python中是非常重要的概念，理解变量的使用对于编写有效的Python代码至关重要。
"""

# 示例代码
# 变量赋值
x = 10
name = "Alice"
print(x)        # 输出: 10
print(name)     # 输出: Alice
# 修改变量值
name = "Bob"
print(name)     # 输出: Bob
# 多重赋值
a, b, c = 1, 2, 3
print(a, b, c)  # 输出: 1 2 3
# 动态类型
x = 10        # x是整数
x = "Hello"   # 现在x是字符串
print(x)      # 输出: Hello