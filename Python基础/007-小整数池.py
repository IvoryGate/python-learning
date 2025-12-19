"""
Python基础.007-小整数池 的 Docstring
在Python中，小整数池（Small Integer Pool）是一个优化机制，用于缓存和重用小范围内的整数对象。
Python默认会缓存从-5到256之间的整数对象，这意味着在这个范围内的整数在程序运行期间只会创建一次，并且所有对该整数的引用都会指向同一个对象。
这种机制的主要目的是提高性能和减少内存使用，因为小整数在程序中被频繁使用。
通过重用这些整数对象，Python可以避免频繁地创建和销毁整数对象，从而提高效率。
例如：
a = 100
b = 100
print(a is b)  # 输出: True，因为100在小整数池中，a和b引用同一个对象
c = 300
d = 300
print(c is d)  # 输出: False，因为300不在小整数池中，c和d引用不同的对象
需要注意的是，小整数池的范围是实现细节，可能会因Python版本或实现而有所不同，但通常情况下，-5到256是被缓存的范围。
理解小整数池有助于更好地理解Python的内存管理和对象引用行为。
"""

# 示例代码
a = 100
b = 100
print("a is b:", a is b)  # 输出: True，因为100在小整数池中 ，a和b引用同一个对象
c = 300
d = 300
print("c is d:", c is d)  # 输出: False，因为300不在小整数池中，c和d引用不同的对象
# 验证小整数池的范围
for i in range(-7, 260):
    x = i
    y = i
    if x is y:
        print(f"{i} is in the small integer pool.")
    else:
        print(f"{i} is NOT in the small integer pool.")
# 注意：输出会显示-5到256之间的整数在小整数池中，其余的不在