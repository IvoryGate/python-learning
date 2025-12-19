
"""
Python基础.022-input函数 的 Docstring
在Python中，`input()`函数用于从用户输入获取数据。它会暂停程序的执行，等待用户输入一行文本，然后将输入的文本作为字符串返回。
`input()`函数在交互式程序和命令行应用程序中非常有用，因为它允许程序与用户进行交互。
1. 基本用法：
使用`input()`函数非常简单。你只需要调用它，并可以选择性地传递一个提示字符串作为参数，以便向用户显示提示信息。
示例代码：
name = input("请输入你的名字: ")
print("你好，" + name + "!")
2. 输入的数据类型：
`input()`函数返回的数据类型始终是字符串（str）。
如果你需要将输入的数据转换为其他类型（如整数或浮点数），你需要使用相应的类型转换函数。
示例代码：
age = input("请输入你的年龄: ")
age = int(age)  # 将输入的字符串转换为整数
print("你明年将会是 " + str(age + 1) + " 岁。")
3. 多行输入：
如果你需要获取多行输入，可以使用循环来多次调用`input()`函数，直到满足某个条件为止。
示例代码：
lines = []
print("请输入多行文本（输入空行结束）:")
while True:
    line = input()
    if line == "":
        break
    lines.append(line)
print("你输入的文本是:")
for l in lines:
    print(l)
4. 注意事项：
- 在Python 2中，`input()`函数的行为与Python 3不同。在Python 2中，`input()`会将输入的内容作为Python表达式进行评估，可能会引发安全问题。建议在Python 2中使用`raw_input()`函数来获取字符串输入。
- 使用`input()`函数时，确保用户输入的数据符合预期的格式，以避免类型转换错误。
总结：
- `input()`函数用于从用户获取输入，并返回一个字符串。
- 可以通过类型转换函数将输入的字符串转换为其他数据类型。
- 可以使用循环来获取多行输入。
理解和正确使用`input()`函数对于编写交互式Python程序非常重要。
"""

# 示例代码
# 基本用法
name = input("请输入你的名字: ")
print("你好，" + name + "!")
# 输入的数据类型转换
age = input("请输入你的年龄: ")
age = int(age)  # 将输入的字符串转换为整数
print("你明年将会是 " + str(age + 1) + " 岁。")
# 多行输入
lines = []
print("请输入多行文本（输入空行结束）:")
while True:
    line = input()
    if line == "":
        break
    lines.append(line)
print("你输入的文本是:")
for l in lines:
    print(l)
# 注意事项示例（Python 3中无需考虑Python 2的input行为）
# 确保输入符合预期格式
number = input("请输入一个数字: ")
try:
    number = float(number)  # 尝试将输入转换为浮点数
    print("你输入的数字是:", number)
except ValueError:
    print("输入无效，请输入一个数字。")