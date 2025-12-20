"""
Python基础.038-迭代器 的 Docstring
迭代器（Iterator）是Python中用于遍历数据集合的一种对象。
它提供了一种统一的方式来访问集合中的元素，而无需暴露集合的底层结构。
理解迭代器的工作原理对于编写高效和简洁的代码非常重要。
1. 迭代器的基本概念：
迭代器是实现了迭代协议的对象，该协议包括两个方法：
- __iter__()：返回迭代器对象本身。
- __next__()：返回集合中的下一个元素。如果没有更多元素可供返回，则引发StopIteration异常。
2. 创建迭代器：
可以通过定义一个类并实现上述两个方法来创建自定义迭代器。示例代码：
class MyIterator:
    def __init__(self, data):
        self.data = data
        self.index = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.index < len(self.data):
            result = self.data[self.index]
            self.index += 1
            return result
        else:
            raise StopIteration
my_iter = MyIterator([1, 2, 3])
3. 使用迭代器：
可以使用for循环或手动调用next()函数来遍历迭代器。示例代码：
my_iter = MyIterator([1, 2, 3])
for item in my_iter:
    print(item)
4. 内置迭代器：
Python提供了许多内置的可迭代对象，如列表、元组和字典，这些对象都可以通过iter()函数转换为迭代器。
示例代码：
my_list = [10, 20, 30]
list_iter = iter(my_list)
print(next(list_iter))  # 输出10
print(next(list_iter))  # 输出20
5. 生成器与迭代器：
生成器（Generator）是创建迭代器的一种简便方法。使用yield关键字可以定义生成器函数。
示例代码：
def my_generator():
    yield 1
    yield 2
    yield 3
gen = my_generator()
for value in gen:
    print(value)
总结：
迭代器是Python中强大的工具，用于遍历各种数据集合。
通过理解迭代器的工作原理和使用方法，可以编写更高效的代码。
掌握生成器可以简化迭代器的创建过程，提高代码的可读性。
"""

# 示例代码
# 自定义迭代器示例
class MyIterator:
    def __init__(self, data):
        self.data = data
        self.index = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.index < len(self.data):
            result = self.data[self.index]
            self.index += 1
            return result
        else:
            raise StopIteration
my_iter = MyIterator([1, 2, 3])
for item in my_iter:
    print(item)
# 使用内置迭代器示例
my_list = [10, 20, 30]
list_iter = iter(my_list)
print(next(list_iter))  # 输出10
print(next(list_iter))  # 输出20
# 生成器示例
def my_generator():
    yield 1
    yield 2
    yield 3
gen = my_generator()
for value in gen:
    print(value)