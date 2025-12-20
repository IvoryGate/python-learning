"""
Python基础.026-条件判断 的 Docstring
条件判断是编程中的基本控制结构之一，用于根据特定条件执行不同的代码块。
在Python中，主要使用if、elif和else语句来实现条件判断。
1. if语句：
if语句用于在条件为True时执行特定代码块。语法如下：
if condition:
    # 执行代码块
示例代码：
age = 18
if age >= 18:
    print("You are an adult.")
2. if-else语句：
if-else语句用于在条件为True时执行一个代码块，否则执行另一个代码块。语法如下：
if condition:
    # 执行代码块1
else:
    # 执行代码块2
示例代码：
age = 16
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")
3. if-elif-else语句：
if-elif-else语句用于在多个条件中进行选择。语法如下：
if condition1:
    # 执行代码块1
elif condition2:
    # 执行代码块2
else:
    # 执行代码块3
示例代码：
score = 85
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
else:
    print("Grade: C or below")
4. 嵌套条件判断：
条件判断语句可以嵌套使用，以处理更复杂的逻辑。示例代码：
num = 10
if num > 0:
    if num % 2 == 0:
        print("Positive even number")
    else:
        print("Positive odd number")
else:
    print("Non-positive number")
5. 条件表达式（Ternary Operator）：
Python还支持条件表达式，用于在一行中进行简单的条件判断。语法如下：
value_if_true if condition else value_if_false
示例代码：
age = 20
status = "Adult" if age >= 18 else "Minor"
print(status)
总结：
条件判断是控制程序流程的重要工具。
通过使用if、elif和else语句，可以根据不同的条件执行不同的代码块，从而实现复杂的逻辑处理。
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