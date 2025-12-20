"""
Python基础.039-生成器 的 Docstring
生成器（Generator）是Python中用于创建迭代器的一种简便方法。
它们允许你在迭代过程中动态生成值，而不是一次性将所有值存储在内存中，从而节省内存空间并提高效率。
理解生成器的工作原理对于编写高效和简洁的代码非常重要。
1. 生成器的基本概念：
生成器是使用yield关键字定义的函数。
与普通函数不同，生成器函数在执行过程中会暂停，
并在每次调用next()时恢复执行，直到遇到下一个yield语句或函数结束。
2. 创建生成器：
可以通过定义一个包含yield语句的函数来创建生成器。示例代码：
def my_generator():
    yield 1
    yield 2
    yield 3
gen = my_generator()
3. 使用生成器：
可以使用for循环或手动调用next()函数来遍历生成器。示例代码：
gen = my_generator()
for value in gen:
    print(value)
4. 生成器表达式：
生成器表达式是一种简洁的创建生成器的方法，类似于列表推导式，但使用圆括号。示例代码：
gen_exp = (x * x for x in range(5))
for value in gen_exp:
    print(value)
5. 应用场景：
- 处理大数据集：生成器可以逐个生成数据项，适合处理大型数据集而不占用大量内存。
- 流式数据处理：生成器适用于需要按需生成数据的场景，如读取文件行或网络数据流。
- 协程：生成器可以用于实现协程，以实现并发编程。
总结：
生成器是Python中强大的工具，用于高效地生成和处理数据序列。
通过理解生成器的工作原理和使用方法，可以编写更高效和简洁的代码。
掌握生成器表达式可以进一步简化代码，提高可读性。
"""

# 示例代码
# 自定义生成器示例
def my_generator():
    yield 1
    yield 2
    yield 3
gen = my_generator()
# 使用生成器示例
for value in gen:
    print(value)
# 生成器表达式示例
gen_exp = (x * x for x in range(5))
for value in gen_exp:
    print(value)
# 应用场景示例：处理大数据集
def read_large_file(file_path):
    with open(file_path, 'r') as file:
        for line in file:
            yield line.strip()
# 假设有一个大文件"large_file.txt"
# for line in read_large_file("large_file.txt"):
#     print(line)
# 应用场景示例：流式数据处理
def count_up_to(n):
    count = 1
    while count <= n:
        yield count
        count += 1
for number in count_up_to(5):
    print(number)
# 应用场景示例：协程
def coroutine_example():
    while True:
        value = (yield)
        print("Received:", value)
coro = coroutine_example()
next(coro)  # 启动协程
coro.send(10)
coro.send(20)
coro.send(30)