"""
Python基础.037-队列和堆栈 的 Docstring
队列（Queue）和堆栈（Stack）是两种常见的数据结构，用于存储和管理数据。
理解它们的工作原理和应用场景对于编写高效的程序非常重要。
1. 堆栈（Stack）：
堆栈是一种遵循“后进先出”（LIFO, Last In First Out）原则的数据结构。
最后添加的元素最先被移除。堆栈常用于函数调用管理、表达式求值等场景。
在Python中，可以使用列表（list）来实现堆栈操作，主要使用append()方法添加元素和pop()方法移除元素。示例代码：
stack = []
# 入栈操作
stack.append(1)
stack.append(2)
stack.append(3)
print("Stack after pushes:", stack)
# 出栈操作
top_element = stack.pop()
print("Popped element:", top_element)
print("Stack after pop:", stack)
2. 队列（Queue）：
队列是一种遵循“先进先出”（FIFO, First In First Out）原则的数据结构。
最先添加的元素最先被移除。队列常用于任务调度、数据缓冲等场景。
在Python中，可以使用collections模块中的deque类来实现队列操作，主要使用append()方法添加元素和popleft()方法移除元素。示例代码：
from collections import deque
queue = deque()
# 入队操作
queue.append(1)
queue.append(2)
queue.append(3)
print("Queue after enqueues:", queue)
# 出队操作
front_element = queue.popleft()
print("Dequeued element:", front_element)
print("Queue after dequeue:", queue)
3. 总结：
- 堆栈适用于需要后进先出处理的场景，如函数调用管理。
- 队列适用于需要先进先出处理的场景，如任务调度。
- 使用Python内置的数据结构（如列表和deque）可以方便地实现堆栈和队列操作。
"""

# 示例代码
# 堆栈示例
stack = []
# 入栈操作
stack.append(1)
stack.append(2)
stack.append(3)
print("Stack after pushes:", stack)
# 出栈操作
top_element = stack.pop()
print("Popped element:", top_element)
print("Stack after pop:", stack)
# 队列示例
from collections import deque
queue = deque()
# 入队操作
queue.append(1)
queue.append(2)
queue.append(3)
print("Queue after enqueues:", queue)
# 出队操作
front_element = queue.popleft()
print("Dequeued element:", front_element)
print("Queue after dequeue:", queue)