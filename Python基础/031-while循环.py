"""
Python基础.031-while循环 的 Docstring
while循环是编程中用于重复执行代码块的基本控制结构之一，直到满足特定条件为止。
在Python中，while循环的语法如下：
while condition:
    # 执行代码块
1. 基本用法：
while循环会在条件为True时重复执行代码块。示例代码：
count = 0
while count < 5:
    print("Count:", count)
    count += 1
2. 使用break语句：
break语句用于提前退出循环，无论条件是否仍为True。示例代码：
count = 0
while True:
    print("Count:", count)
    count += 1
    if count >= 5:
        break
3. 使用continue语句：
continue语句用于跳过当前循环的剩余代码，直接进入下一次循环判断。示例代码：
count = 0
while count < 5:
    count += 1
    if count == 3:
        continue
    print("Count:", count)
4. 使用else子句：
while循环可以与else子句结合使用，当循环正常结束（即条件变为False）时执行else块。示例代码：
count = 0
while count < 5:
    print("Count:", count)
    count += 1
else:
    print("Loop ended normally.")
5. 嵌套while循环：
while循环可以嵌套使用，以处理更复杂的逻辑。示例代码：
i = 1
while i <= 3:
    j = 1
    while j <= 2:
        print(f"i: {i}, j: {j}")
        j += 1
    i += 1
总结：
while循环是实现重复执行代码块的重要工具。
通过合理使用break、continue和else子句，可以增强循环的控制能力。
理解和掌握while循环对于编写高效的程序至关重要。
"""

# 示例代码
# 基本用法示例
count = 0
while count < 5:
    print("Count:", count)
    count += 1
# 使用break语句示例
count = 0
while True:
    print("Count:", count)
    count += 1
    if count >= 5:
        break
# 使用continue语句示例
count = 0
while count < 5:
    count += 1
    if count == 3:
        continue
    print("Count:", count)
# 使用else子句示例
count = 0
while count < 5:
    print("Count:", count)
    count += 1
else:
    print("Loop ended normally.")
# 嵌套while循环示例
i = 1
while i <= 3:
    j = 1
    while j <= 2:
        print(f"i: {i}, j: {j}")
        j += 1
    i += 1