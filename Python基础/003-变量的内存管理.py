"""
Python基础.003-变量的内存管理 的 Docstring
变量的内存管理是Python中一个重要的概念。Python使用自动内存管理机制，通过引用计数和垃圾回收来管理内存。
每当一个变量被创建时，Python会在内存中分配空间来存储该变量的值，并维护一个引用计数器来跟踪有多少个引用指向该对象。
当一个变量不再被引用时，引用计数器会减少，当计数器为零时，Python会自动释放该内存空间。
例如：
a = [1, 2, 3]  # 创建一个列表对象，引用计数为1
b = a          # 现在b也引用同一个列表对象，引用计数为2
del a          # 删除a的引用，引用计数减少为1
del b          # 删除b的引用，引用计数减少为0，内存被释放
Python还使用垃圾回收机制来处理循环引用的情况，即两个或多个对象互相引用，导致引用计数永远不为零。
垃圾回收器会定期检查这些循环引用，并释放不再使用的内存。
理解变量的内存管理有助于编写高效的Python代码，避免内存泄漏和优化性能。
"""

# 示例代码
import sys
import gc   # 导入垃圾回收模块
# 创建一个列表对象
a = [1, 2, 3]
print("引用计数（创建后）:", sys.getrefcount(a))  # 输出: 2 (getrefcount会多算一个临时引用)
# 创建另一个引用
b = a
print("引用计数（创建b后）:", sys.getrefcount(a))  # 输出: 3
# 删除一个引用
del a
print("引用计数（删除a后）:", sys.getrefcount(b))  # 输出: 2
# 删除另一个引用
del b
# 手动触发垃圾回收
gc.collect()
print("内存已释放") # 输出: 内存已释放
# 循环引用示例
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
node1 = Node(1)
node2 = Node(2)
node1.next = node2
node2.next = node1  # 创建循环引用
del node1
del node2
gc.collect()
print("循环引用的内存已释放") # 输出: 循环引用的内存已释放