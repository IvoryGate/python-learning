"""
Python基础.013-字典类型 的 Docstring
字典（dictionary）是Python中的一种内置数据类型，用于存储键值对（key-value pairs）。
每个键（key）与一个值（value）相关联，键必须是唯一的，而值可以是任何数据类型。
字典使用大括号 `{}` 来定义，键和值之间使用冒号 `:` 分隔，多个键值对之间使用逗号 `,` 分隔。
创建字典的基本语法如下：
my_dict = {'key1': 'value1', 'key2': 'value2'}
访问字典中的值可以通过键来实现，例如：
print(my_dict['key1'])  # 输出: value1
修改字典中的值也很简单，只需通过键赋值即可：
my_dict['key2'] = 'new_value2'
print(my_dict)  # 输出: {'key1': 'value1', 'key2': 'new_value2'}
字典还支持多种操作和方法，如添加、删除和遍历等。常用的方法包括：
- `keys()`: 返回字典中所有的键
- `values()`: 返回字典中所有的值
- `items()`: 返回字典中所有的键值对
- `get()`: 根据键获取对应的值，若键不存在则返回默认值
- `pop()`: 删除指定键的键值对并返回对应的值
- `update()`: 更新字典中的键值对，可以添加新的键值对或修改已有的键值对
""" 

# 示例代码
# 创建字典
my_dict = {'name': 'Alice', 'age': 30, 'city': 'New York'}
print("初始字典:", my_dict)
# 访问字典中的值
print("访问'name'键的值:", my_dict['name'])  # 输出: Alice
# 修改字典中的值
my_dict['age'] = 31
print("修改后的字典:", my_dict)  # 输出: {'name': 'Alice', 'age': 31, 'city': 'New York'}
# 添加新的键值对
my_dict['job'] = 'Engineer'
print("添加新键值对后的字典:", my_dict)  # 输出: {'name': 'Alice', 'age': 31, 'city': 'New York', 'job': 'Engineer'}
# 删除键值对
removed_value = my_dict.pop('city')
print("删除'city'键后的字典:", my_dict)  # 输出: {'name': 'Alice', 'age': 31, 'job': 'Engineer'}
print("被删除的值:", removed_value)  # 输出: New York
# 遍历字典
print("遍历字典的键值对:")
for key, value in my_dict.items():
    print(f"{key}: {value}")
# 使用字典方法
print("字典的所有键:", my_dict.keys())  # 输出: dict_keys(['name', 'age', 'job'])
print("字典的所有值:", my_dict.values())  # 输出: dict_values(['Alice', 31, 'Engineer'])
print("使用get方法获取'age'键的值:", my_dict.get('age'))  # 输出: 31
# 更新字典
my_dict.update({'age': 32, 'city': 'Los Angeles'})
print("更新后的字典:", my_dict)  # 输出: {'name': 'Alice', 'age': 32, 'job': 'Engineer', 'city': 'Los Angeles'}