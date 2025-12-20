"""
Python基础.029-if判断 的 Docstring
if判断是编程中用于根据条件执行不同代码块的基本控制结构。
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
if判断是控制程序流程的重要工具。
通过使用if、elif和else语句，可以根据不同的条件执行不同的代码块，从而实现复杂的逻辑处理。
"""

# 示例代码
# if语句示例
age = 18
if age >= 18:
    print("You are an adult.")
# if-else语句示例
age = 16
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")
# if-elif-else语句示例
score = 85
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
else:
    print("Grade: C or below.")
# 嵌套条件判断示例
num = 10
if num > 0:
    if num % 2 == 0:
        print("Positive even number")
    else:
        print("Positive odd number")
else:
    print("Non-positive number")
# 条件表达式示例
age = 20
status = "Adult" if age >= 18 else "Minor"
print(status)
# 复杂条件判断示例
temperature = 25
is_sunny = True
if temperature > 20:
    if is_sunny:
        print("It's a warm and sunny day!")
    else:
        print("It's warm but not sunny.")
else:
    print("It's a bit chilly today.")
