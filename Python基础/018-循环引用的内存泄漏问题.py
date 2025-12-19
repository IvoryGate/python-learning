"""
Python基础.018-循环引用的内存泄漏问题 的 Docstring
在Python中，循环引用是指两个或多个对象相互引用，形成一个循环链。
当这些对象不再被外部引用时，它们不会被垃圾回收器回收，从而导致内存泄漏。
1. 循环引用的定义：
   - 当对象A包含对对象B的引用，而对象B又包含对对象A的引用时，就形成了循环引用。
2. 循环引用的影响：
   - Python的垃圾回收机制（GC）会处理循环引用，但这个过程可能不是即时的。
   - 如果循环引用的对象数量很多，可能会导致内存使用增加和性能下降。
3. 如何避免循环引用：
   - 使用弱引用（weakref模块）来打破循环。
   - 在适当的时候手动删除不必要的引用。
4. 示例代码：
# 创建两个相互引用的对象
class Node:
    def __init__(self, value):
        self.value = value
        self.ref = None

node1 = Node(1)
node2 = Node(2)
node1.ref = node2
node2.ref = node1

# 删除外部引用
del node1, node2

# 此时由于循环引用，这些对象不会被立即回收
"""

# 示例代码
import gc   # 导入垃圾回收模块
# 创建两个相互引用的对象
class Node:
    def __init__(self, value):
        self.value = value
        self.ref = None
node1 = Node(1)
node2 = Node(2)
node1.ref = node2
node2.ref = node1
# 删除外部引用
del node1
del node2
# 手动触发垃圾回收
gc.collect()
print("循环引用的内存已释放") # 输出: 循环引用的内存已释放
# 进一步示例：使用弱引用打破循环引用
import weakref
class WeakNode:
    def __init__(self, value):
        self.value = value
        self.ref = None # 使用弱引用
nodeA = WeakNode(1)
nodeB = WeakNode(2)
nodeA.ref = weakref.ref(nodeB) # 弱引用
nodeB.ref = weakref.ref(nodeA) # 弱引用
# 删除外部引用
del nodeA
del nodeB
# 手动触发垃圾回收
gc.collect()
print("使用弱引用打破循环引用的内存已释放") # 输出: 使用弱引用打破循环引用的内存已释放