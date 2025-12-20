"""
Python基础.027-逻辑运算 的 Docstring
逻辑运算是编程中用于组合多个条件判断的基本操作。在Python中，主要使用以下三种逻辑运算符：
1. and（与运算）：
and运算符用于连接两个条件，只有当两个条件都为True时，整个表达式才为True。否则，结果为False。
语法：
condition1 and condition2
示例代码：
age = 20
if age >= 18 and age <= 65:
    print("Eligible for work.")
2. or（或运算）：
or运算符用于连接两个条件，只要其中一个条件为True，整个表达式就为True。
只有当两个条件都为False时，结果才为False。
语法：
condition1 or condition2
示例代码：
day = "Saturday"
if day == "Saturday" or day == "Sunday":
    print("It's the weekend!")
3. not（非运算）：
not运算符用于取反一个条件的布尔值。如果条件为True，使用not后结果为False；
如果条件为False，使用not后结果为True。
语法：
not condition
示例代码：
is_raining = False
if not is_raining:
    print("It's a sunny day!")
4. 组合使用逻辑运算符：
逻辑运算符可以组合使用，以构建更复杂的条件判断。需要注意运算符的优先级，通常使用括号来明确运算顺序。
示例代码：
age = 30
is_employed = True
if (age >= 18 and age <= 65) and is_employed:
    print("Eligible for work and employed.")
总结：
逻辑运算符是构建复杂条件判断的强大工具。
通过合理使用and、or和not运算符，可以实现灵活的程序控制逻辑。
"""

# 示例代码
# and运算符示例
age = 20
if age >= 18 and age <= 65:
    print("Eligible for work.")
# or运算符示例
day = "Saturday"
if day == "Saturday" or day == "Sunday":
    print("It's the weekend!")
# not运算符示例
is_raining = False
if not is_raining:
    print("It's a sunny day!")
# 组合使用逻辑运算符示例
age = 30
is_employed = True
if (age >= 18 and age <= 65) and is_employed:
    print("Eligible for work and employed.")
# 复杂条件判断示例
temperature = 25
is_sunny = True
if (temperature > 20 and is_sunny) or (temperature <= 20 and not is_sunny):
    print("It's a good day for outdoor activities.")