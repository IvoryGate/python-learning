"""
Python基础.030-浅拷贝与深拷贝 的 Docstring
浅拷贝和深拷贝是Python中用于复制对象的两种不同方法，主要用于处理可变对象（如列表、字典等）。
理解它们的区别对于避免意外修改原始对象非常重要。
1. 浅拷贝（Shallow Copy）：
浅拷贝创建一个新的对象，但不复制嵌套对象的内容。
新对象中的嵌套对象仍然引用原始对象中的嵌套对象。
可以使用内置的copy模块中的copy()函数或对象的切片操作来实现浅拷贝。
示例代码：
import copy
original_list = [1, 2, [3, 4]]
shallow_copied_list = copy.copy(original_list)
shallow_copied_list[2][0] = 'Changed'
print("Original List after shallow copy modification:", original_list)
2. 深拷贝（Deep Copy）：
深拷贝创建一个新的对象，并递归地复制所有嵌套对象的内容。
新对象及其嵌套对象都是独立的，与原始对象没有任何引用关系。
可以使用内置的copy模块中的deepcopy()函数来实现深拷贝。
示例代码：
import copy
original_list = [1, 2, [3, 4]]
deep_copied_list = copy.deepcopy(original_list)
deep_copied_list[2][0] = 'Changed'
print("Original List after deep copy modification:", original_list)
3. 总结：
- 浅拷贝适用于对象中嵌套对象不需要独立修改的情况。
- 深拷贝适用于对象中嵌套对象需要独立修改的情况。
- 使用copy模块中的copy()和deepcopy()函数可以方便地实现浅拷贝和深拷贝。
"""

# 示例代码
import copy
# 浅拷贝示例
original_list = [1, 2, [3, 4]]
shallow_copied_list = copy.copy(original_list)
shallow_copied_list[2][0] = 'Changed'
print("Original List after shallow copy modification:", original_list)
# 深拷贝示例
original_list = [1, 2, [3, 4]]
deep_copied_list = copy.deepcopy(original_list)
deep_copied_list[2][0] = 'Changed'
print("Original List after deep copy modification:", original_list)
# 浅拷贝与深拷贝的对比示例
original_dict = {'a': 1, 'b': [2, 3]}
shallow_copied_dict = copy.copy(original_dict)
deep_copied_dict = copy.deepcopy(original_dict)
shallow_copied_dict['b'][0] = 'Changed in shallow copy'
deep_copied_dict['b'][1] = 'Changed in deep copy'
print("Original Dict after shallow copy modification:", original_dict)
print("Shallow Copied Dict:", shallow_copied_dict)
print("Deep Copied Dict:", deep_copied_dict)
# 函数中使用浅拷贝和深拷贝示例
def modify_list(lst):
    shallow_copy = copy.copy(lst)
    deep_copy = copy.deepcopy(lst)
    shallow_copy[2][0] = 'Modified in shallow copy'
    deep_copy[2][1] = 'Modified in deep copy'
    return shallow_copy, deep_copy
original_list = [1, 2, [3, 4]]
shallow_result, deep_result = modify_list(original_list)
print("Original List after function modification:", original_list)
print("Shallow Copy Result from function:", shallow_result)
print("Deep Copy Result from function:", deep_result)