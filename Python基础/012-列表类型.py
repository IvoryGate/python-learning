"""
Python基础.012-列表类型 的 Docstring
列表是Python中一种常用的数据结构，用于存储有序的元素集合。列表使用方括号`[]`表示，元素之间用逗号分隔。
列表中的元素可以是不同类型的数据，包括数字、字符串、甚至其他列表。
创建列表的示例代码：
my_list = [1, 2, 3, "hello", [4, 5]]
访问列表元素可以通过索引进行，索引从0开始。例如：
print(my_list[0])  # 输出: 1
print(my_list[3])  # 输出: hello
修改列表元素也很简单，只需通过索引赋值即可：
my_list[1] = 20
print(my_list)  # 输出: [1, 20, 3, 'hello', [4, 5]]
列表还支持多种操作，如添加、删除和切片等。常用的方法包括：
- `append()`: 在列表末尾添加一个元素
- `insert()`: 在指定位置插入一个元素
- `remove()`: 删除列表中第一个匹配的元素
- `pop()`: 删除并返回指定位置的元素，默认是最后一个
- 切片操作：获取列表的子集，例如`my_list[1:4]`获取索引1到3的元素
"""

# 示例代码
# 创建列表
my_list = [1, 2, 3, "hello", [4, 5]]
print("初始列表:", my_list)
# 访问列表元素
print("访问第一个元素:", my_list[0])  # 输出: 1
print("访问第四个元素:", my_list[3])  # 输出: hello
# 修改列表元素
my_list[1] = 20
print("修改后的列表:", my_list)  # 输出: [1, 20, 3, 'hello', [4, 5]]
# 添加元素
my_list.append("world")
print("添加元素后的列表:", my_list)  # 输出: [1, 20, 3, 'hello', [4, 5], 'world']
my_list.insert(2, 15)
print("插入元素后的列表:", my_list)  # 输出: [1, 20, 15, 3, 'hello', [4, 5], 'world']
# 删除元素
my_list.remove(3)
print("删除元素后的列表:", my_list)  # 输出: [1, 20, 15, 'hello', [4, 5], 'world']
popped_element = my_list.pop()
print("弹出元素:", popped_element)  # 输出: world
print("弹出元素后的列表:", my_list)  # 输出: [1, 20, 15, 'hello', [4, 5]]
# 切片操作
sub_list = my_list[1:4]
print("切片得到的子列表:", sub_list)  # 输出: [20, 15, 'hello']