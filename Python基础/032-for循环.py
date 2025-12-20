"""
Python基础.032-for循环 的 Docstring
for循环是编程中用于遍历序列（如列表、元组、字符串等）或其他可迭代对象的基本控制结构之一。
在Python中，for循环的语法如下：
for item in iterable:
    # 执行代码块
1. 基本用法：
for循环会依次取出可迭代对象中的每个元素，并执行代码块。示例代码：
fruits = ['apple', 'banana', 'cherry']
for fruit in fruits:
    print("Fruit:", fruit)
2. 使用range()函数：
range()函数用于生成一个整数序列，常与for循环结合使用以实现特定次数的循环。示例代码：
for i in range(5):
    print("Number:", i)
3. 遍历字符串：
字符串也是可迭代对象，可以使用for循环逐字符遍历。示例代码：
text = "Hello"
for char in text:
    print("Character:", char)
4. 遍历字典：
字典可以使用for循环遍历其键、值或键值对。示例代码：
student_scores = {'Alice': 85, 'Bob': 92, 'Charlie': 78}
# 遍历键
for student in student_scores:
    print("Student:", student)
# 遍历值
for score in student_scores.values():
    print("Score:", score)
# 遍历键值对
for student, score in student_scores.items():
    print(f"{student}: {score}")
5. 使用break和continue语句：
break语句用于提前退出循环，continue语句用于跳过当前循环的剩余代码，直接进入下一次循环判断。示例代码：
for i in range(10):
    if i == 5:
        break
    if i % 2 == 0:
        continue
    print("Odd Number:", i)
总结：
for循环是遍历可迭代对象的重要工具。
通过合理使用range()函数、break和continue语句，可以增强循环的控制能力。
理解和掌握for循环对于编写高效的程序至关重要。
"""

# 示例代码
# 基本用法示例
fruits = ['apple', 'banana', 'cherry']
for fruit in fruits:
    print("Fruit:", fruit)
# 使用range()函数示例
for i in range(5):
    print("Number:", i)
# 遍历字符串示例
text = "Hello"
for char in text:
    print("Character:", char)
# 遍历字典示例
student_scores = {'Alice': 85, 'Bob': 92, 'Charlie': 78}
# 遍历键
for student in student_scores:
    print("Student:", student)
# 遍历值
for score in student_scores.values():
    print("Score:", score)
# 遍历键值对
for student, score in student_scores.items():
    print(f"{student}: {score}")
# 使用break和continue语句示例
for i in range(10):
    if i == 5:
        break
    if i % 2 == 0:
        continue
    print("Odd Number:", i)
# 嵌套for循环示例
for i in range(1, 4):
    for j in range(1, 3):
        print(f"i: {i}, j: {j}")
# 列表推导式示例
squares = [x**2 for x in range(5)]
print("Squares:", squares)